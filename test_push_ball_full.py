"""
推球小游戏完整流程测试
模拟朝夕心愿中"小游戏"任务的完整流程
"""

import sys
sys.path.insert(0, r'd:\A1\Whimbox1')

from whimbox.task.navigation_task.auto_path_task import AutoPathTask

if __name__ == "__main__":
    print("=" * 60)
    print("推球小游戏完整流程测试")
    print("=" * 60)
    print("测试流程：")
    print("1. 自动寻路到推球NPC（朝夕心愿_小游戏_推球.json）")
    print("2. 到达后触发 MINIGAME action")
    print("3. 执行 PushBallTask（对话->推球->领奖）")
    print("=" * 60)
    print("\n请确保：")
    print("- 游戏已打开")
    print("- 角色在大世界")
    print("- 有噗灵支付游戏费用")
    print("- scripts/朝夕心愿_小游戏_推球.json 路径文件存在")
    print("=" * 60)
    
    input("\n按回车键开始测试...")
    
    try:
        # 创建自动寻路任务，使用推球路径
        print("\n[1/3] 创建自动寻路任务...")
        task = AutoPathTask(path_name="朝夕心愿_小游戏_推球")
        
        print("[2/3] 开始自动寻路...")
        result = task.task_run()
        
        print("\n" + "=" * 60)
        print(f"[3/3] 测试结果")
        print("=" * 60)
        print(f"状态: {result.status}")
        print(f"消息: {result.message}")
        if result.data:
            print(f"数据: {result.data}")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n测试出错: {e}")
        import traceback
        traceback.print_exc()
        
    input("\n按回车键退出...")
