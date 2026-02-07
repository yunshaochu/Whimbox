"""
测试脚本：只运行朝夕心愿中的"打怪"任务
跳过实际检测，伪造只有"打怪"未完成的场景
"""

import sys
sys.path.insert(0, r'd:\A1\Whimbox1')

from whimbox.task.task_template import register_step
from whimbox.task.daily_task.zhaoxi_task import ZhaoxiTask
from whimbox.task.daily_task.cvar import DAILY_TASK_FIGHT

class FakeZhaoxiTask(ZhaoxiTask):
    """伪造的朝夕心愿任务，只包含"打怪"任务"""
    
    @register_step("【测试】伪造检查完成情况")
    def step1(self):
        """跳过检查，直接设置需要打怪"""
        self.current_score = 0  # 假装0分，需要完成任务
        self.need_cost_energy = 0
        self.log_to_gui("【测试模式】伪造：朝夕心愿0分，需要完成任务")
    
    @register_step("【测试】执行打怪任务")
    def step2(self):
        """直接执行打怪任务"""
        from whimbox.task.navigation_task.auto_path_task import AutoPathTask
        
        self.log_to_gui(f"【测试模式】开始执行打怪任务")
        task = AutoPathTask(path_name="巨森码头-战斗任务")
        result = task.task_run()
        
        if result.status == "success":
            self.update_task_result(message="打怪任务完成")
        else:
            self.update_task_result(status="failed", message="打怪任务失败")


if __name__ == "__main__":
    print("=" * 60)
    print("朝夕心愿 - 只测试打怪任务")
    print("=" * 60)
    print("测试说明：")
    print("1. 伪造朝夕心愿进度为0分")
    print("2. 伪造未完成任务只有打5个魔气怪")
    print("3. 执行自动寻路到巨森码头刷怪")
    print("4. 路线会执行30次刷怪（较多，可随时Ctrl+C停止）")
    print("=" * 60)
    print("\n请确保：")
    print("- 游戏已打开")
    print("- 角色在大世界")
    print("- 分辨率16:9")
    print("- scripts/巨森码头-战斗任务.json 存在")
    print("- 有足够的噗灵/能量（如果需要）")
    print("=" * 60)
    
    input("\n按回车键开始测试...")
    
    try:
        print("\n【开始】创建伪造任务...")
        task = FakeZhaoxiTask()
        
        print("【开始】执行任务...")
        result = task.task_run()
        
        print("\n" + "=" * 60)
        print("【测试完成】")
        print("=" * 60)
        print(f"状态: {result.status}")
        print(f"消息: {result.message}")
        if result.data:
            print(f"数据: {result.data}")
        print("=" * 60)
        
    except KeyboardInterrupt:
        print("\n\n【用户手动停止】")
    except Exception as e:
        print(f"\n【测试出错】{e}")
        import traceback
        traceback.print_exc()
        
    input("\n按回车键退出...")
