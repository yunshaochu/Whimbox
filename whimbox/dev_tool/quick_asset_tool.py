'''
一键UI资源生成工具

使用方法：
python quick_asset_tool.py

操作步骤：
1. 确保游戏界面已经打开
2. 运行工具，自动截图
3. 鼠标拖拽框选按钮/UI区域
4. 按 S 保存，输入名称
5. 按 Enter 继续下一个
'''

import cv2
import numpy as np
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from whimbox.interaction.interaction_core import itt
from whimbox.common.path_lib import ASSETS_PATH


def main():
    print("=" * 50)
    print("🎮 一键UI资源生成工具")
    print("=" * 50)
    print()
    print("操作：拖拽框选 | S保存 | R刷新 | Q退出")
    print()
    
    input("准备好后按 Enter 开始...")
    
    # 配置
    scale = 0.6
    window_name = "框选区域 (S保存)"
    cv2.namedWindow(window_name)
    
    while True:
        # 截图
        print("\n正在截图...")
        img = itt.capture()
        h, w = img.shape[:2]
        print(f"截图完成: {w}x{h}")
        
        # 显示
        display = cv2.resize(img, None, fx=scale, fy=scale)
        cv2.imshow(window_name, display)
        
        # 状态
        drawing = False
        start_point = None
        selected_rect = None
        
        def mouse_callback(event, x, y, flags, param):
            nonlocal drawing, start_point, selected_rect
            
            orig_x = int(x / scale)
            orig_y = int(y / scale)
            
            if event == cv2.EVENT_LBUTTONDOWN:
                drawing = True
                start_point = (orig_x, orig_y)
                
            elif event == cv2.EVENT_MOUSEMOVE and drawing:
                temp = img.copy()
                cv2.rectangle(temp, start_point, (orig_x, orig_y), (0, 255, 255), 2)
                info = f"({min(start_point[0],orig_x)},{min(start_point[1],orig_y)}) - ({max(start_point[0],orig_x)},{max(start_point[1],orig_y)})"
                cv2.putText(temp, info, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
                cv2.imshow(window_name, cv2.resize(temp, None, fx=scale, fy=scale))
                
            elif event == cv2.EVENT_LBUTTONUP:
                drawing = False
                x1 = min(start_point[0], orig_x)
                y1 = min(start_point[1], orig_y)
                x2 = max(start_point[0], orig_x)
                y2 = max(start_point[1], orig_y)
                selected_rect = (x1, y1, x2, y2)
                print(f"\n✓ 选中: ({x1},{y1})-({x2},{y2})  按S保存")
        
        cv2.setMouseCallback(window_name, mouse_callback)
        
        # 等待操作
        saved = False
        while not saved:
            key = cv2.waitKey(100) & 0xFF
            
            if key == ord('q'):
                cv2.destroyAllWindows()
                print("\n👋 再见!")
                return
                
            elif key == ord('r'):
                print("\n刷新截图...")
                break  # 跳出内层循环，重新截图
                
            elif key == ord('s'):
                if selected_rect is None:
                    print("\n❌ 请先框选区域！")
                    continue
                
                # 输入名称
                name = input("\n资源名称: ").strip()
                if not name:
                    print("❌ 名称不能为空")
                    continue
                
                x1, y1, x2, y2 = selected_rect
                
                # 生成并保存
                print("生成中...")
                result = np.zeros((h, w, 3), dtype=np.uint8)
                result[y1:y2, x1:x2] = img[y1:y2, x1:x2]
                
                output_dir = os.path.join(ASSETS_PATH, "imgs", "Windows", "UI")
                os.makedirs(output_dir, exist_ok=True)
                output_path = os.path.join(output_dir, f"{name}.png")
                cv2.imwrite(output_path, result)
                
                print(f"✅ 已保存: {name}.png")
                print(f"   区域: ({x1},{y1},{x2},{y2})")
                
                # 输出注册代码
                print("\n" + "-" * 40)
                print(f'"{name}": {{')
                print(f'  "rel_path": "imgs\\\\Windows\\\\UI\\\\{name}.png"')
                print(f'}}')
                print("-" * 40)
                
                saved = True
        
        # 保存后询问是否继续
        if saved:
            print("\n" + "=" * 50)
            cont = input("继续下一个? (y/n): ").strip().lower()
            if cont != 'y':
                cv2.destroyAllWindows()
                print("\n👋 再见!")
                return
            # 继续循环，自动重新截图


if __name__ == "__main__":
    main()
