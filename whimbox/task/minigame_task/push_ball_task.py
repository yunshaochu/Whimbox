# 推球小游戏任务

from whimbox.task.task_template import *
from whimbox.ui.ui_assets import *
from whimbox.interaction.interaction_core import itt
from whimbox.common.keybind import keybind
from whimbox.common.utils.ui_utils import *
from whimbox.common.utils.utils import *


class PushBallTask(TaskTemplate):
    """推球小游戏任务"""
    
    def __init__(self):
        super().__init__("push_ball_task")
        self.max_retry_times = 3  # 最大重试次数
        self.retry_times = 0
    
    def handle_finally(self):
        """任务结束时不自动返回主页面"""
        pass
    
    @register_step("与NPC对话开始小游戏")
    def step1(self):
        """与NPC对话并进入游戏"""
        itt.delay(1, comment="等待对话交互按钮出现")
        itt.key_press(keybind.KEYBIND_INTERACTION)
        wait_until_appear(IconSkipDialog, retry_time=5)
        if itt.get_img_existence(IconPageMainFeature):
            raise Exception("未进入NPC对话")
        skip_dialog()
        if not scroll_find_click(AreaDialogSelection, "开始游戏", str_match_mode=1):
            raise Exception("未找到对话选项：开始游戏")
        skip_dialog()
        if not scroll_find_click(AreaDialogSelection, "没问题", str_match_mode=1):
            raise Exception("未找到对话选项：支付噗灵")
        skip_dialog()
    
    @register_step("推球")
    def step2(self):
        """推球游戏过程，实时检测重试和结束"""
        self.log_to_gui("开始推球")
        
        # 等待小游戏开始（主界面标志消失）
        timeout = 5
        start_time = time.time()
        while time.time() - start_time < timeout:
            if not itt.get_img_existence(IconPageMainFeature):
                break
            itt.delay(0.1)
        
        # 推球主循环
        max_game_time = 120  # 最大游戏时间120秒
        game_start_time = time.time()
        
        while not self.need_stop():
            # 检查游戏超时
            if time.time() - game_start_time > max_game_time:
                self.log_to_gui("游戏超时")
                break
            
            # 检测重试按钮（游戏中失败）
            if itt.get_img_existence(ButtonMinigameRetry):
                self.log_to_gui("检测到重试按钮，点击重试")
                itt.appear_then_click(ButtonMinigameRetry)
                wait_until_appear_then_click(ButtonMinigameRetryOk, retry_time=3)
                self.retry_times += 1
                if self.retry_times >= self.max_retry_times:
                    self.log_to_gui(f"已重试{self.max_retry_times}次，退出")
                    wait_until_appear_then_click(ButtonMinigameQuit, retry_time=5)
                    self.update_task_result(status=STATE_TYPE_FAILED, message="推球游戏失败")
                    return 'step4'
                continue
            
            # 检测游戏是否结束（主界面出现或NPC对话出现）
            if itt.get_img_existence(IconPageMainFeature):
                self.log_to_gui("游戏结束，主界面出现")
                break
            
            # 检测NPC对话出现（推球成功后的结算对话）
            if itt.get_img_existence(IconSkipDialog):
                self.log_to_gui("游戏成功，进入NPC对话")
                break
            
            # 推球：按F键
            itt.key_press('f')
            itt.delay(0.1)
        
        self.log_to_gui("推球过程结束")
    
    @register_step("检查是否失败")
    def step3(self):
        """检查游戏结果，处理失败情况"""
        itt.delay(1, comment="等待游戏结算")
        
        # 如果当前在NPC对话界面，说明游戏成功
        if itt.get_img_existence(IconSkipDialog):
            self.log_to_gui("检测到NPC对话，游戏成功")
            return 'step4'
        
        # 如果主界面没有出现，说明可能卡住了
        if not itt.get_img_existence(IconPageMainFeature):
            self.log_to_gui("未检测到主界面，尝试ESC退出")
            itt.key_press("esc")
            itt.delay(0.5)
            
            if itt.get_img_existence(AreaMinigameEscSelect):
                scroll_find_click(AreaMinigameEscSelect, "退出", str_match_mode=1)
                wait_until_appear_then_click(ButtonMinigameRetryOk)
                wait_until_appear_then_click(ButtonMinigameQuit, retry_time=5)
            
            self.update_task_result(status=STATE_TYPE_FAILED, message="推球游戏异常退出")
            return 'step4'
        
        self.log_to_gui("推球游戏成功完成")
    
    @register_step("结束小游戏")
    def step4(self):
        """领取奖励并退出"""
        # 如果当前在NPC对话界面，先处理对话
        if itt.get_img_existence(IconSkipDialog):
            skip_dialog()
            if skip_get_award():
                self.update_task_result(message="成功领取推球游戏奖励")
            skip_dialog()
            if not scroll_find_click(AreaDialogSelection, "谢谢你", str_match_mode=1):
                self.log_to_gui("未找到对话选项：谢谢你")
            skip_dialog()
        
        # 等待回到主界面
        if not wait_until_appear(IconPageMainFeature, retry_time=10):
            self.log_to_gui("等待主界面超时")
            return
        
        self.log_to_gui("推球小游戏任务完成")


if __name__ == "__main__":
    task = PushBallTask()
    task.task_run()
