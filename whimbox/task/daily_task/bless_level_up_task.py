"""
祝福闪光升级任务
"""

from whimbox.task.task_template import *
from whimbox.ui.ui import ui_control
from whimbox.ui.page_assets import *
from whimbox.ui.ui_assets import *
from whimbox.interaction.interaction_core import itt
from whimbox.common.utils.ui_utils import *
import time


class BlessLevelUpTask(TaskTemplate):
    """祝福闪光升级任务"""
    
    def __init__(self):
        super().__init__("bless_level_up_task")
    
    def handle_finally(self):
        """任务结束时不需要自动返回主页面，由最后的 step 处理"""
        pass
    
    @register_step("正在前往祝福闪光")
    def step1(self):
        """通过ESC菜单进入祝福闪光"""
        ui_control.goto_page(page_esc)
        if not scroll_find_click(AreaEscEntrances, "祝福闪光", str_match_mode=1):
            raise Exception("祝福闪光入口未找到")
        time.sleep(1)  # 等待页面跳转动画

    @register_step("选择祝福闪光")
    def step2(self):
        """点击选择祝福闪光按钮"""
        time.sleep(0.5)

        # itt.move_and_click((1855, 1025))

        if not wait_until_appear_then_click(ButtonChooseBless):
            logger.info("未找到选择祝福闪光按钮，尝试点击按钮可能存在的位置")
            itt.move_and_click((1855, 1025))
        time.sleep(0.5)
    
    @register_step("进入升级界面")
    def step3(self):
        """点击祝福升级按钮"""
        if not wait_until_appear_then_click(ButtonBlessLevelUp1):
            raise Exception("未找到祝福升级按钮")
        time.sleep(0.5)
    
    @register_step("选择升级材料")
    def step4(self):
        """点击选择升级材料按钮"""
        if not wait_until_appear_then_click(ButtonChooseLevelUpMaterial):
            raise Exception("未找到选择升级材料按钮")
        time.sleep(0.5)
    
    @register_step("选择闪光粒子")
    def step5(self):
        """点击闪光粒子材料"""
        if not wait_until_appear_then_click(ButtonShiningParticle):
            raise Exception("未找到闪光粒子材料")
        time.sleep(0.5)
    
    @register_step("添加材料")
    def step6(self):
        """点击4次添加材料按钮"""
        for i in range(4):
            if not wait_until_appear_then_click(ButtonAddLevelUpMaterial):
                raise Exception(f"第{i+1}次添加材料失败")
            time.sleep(0.3)
    
    @register_step("确认材料")
    def step7(self):
        """点击确认材料按钮"""
        if not wait_until_appear_then_click(ButtonConfirmMaterial):
            raise Exception("未找到确认材料按钮")
        time.sleep(0.5)
    
    @register_step("确认升级")
    def step8(self):
        """点击最终确认升级按钮"""
        if not wait_until_appear_then_click(ButtonBlessLevelUp2):
            raise Exception("未找到确认升级按钮")
        time.sleep(0.5)
        self.update_task_result(message="祝福闪光升级完成")
    
    @register_step("取消结算动画")
    def step9(self):
        """点击空白处取消结算动画"""
        for i in range(3):
            itt.move_and_click((900, 70))
            time.sleep(0.3)

    @register_step("返回主页面")
    def step10(self):
        """返回主页面"""
        back_to_page_main()


if __name__ == "__main__":
    task = BlessLevelUpTask()
    task.task_run()
