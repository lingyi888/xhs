import os
import subprocess

# 目标pyc文件（已修复头的 sm_v3.pyc）
target_pyc = "sm_v3.pyc"
output_py = "sm_v3_310.py"

# 检查文件是否存在
if not os.path.exists(target_pyc):
    print(f"❌ 未找到 {target_pyc}，请确认文件路径！")
    input("按回车退出...")
    exit()

# 用 decompyle3 反编译（适配Python 3.10）
try:
    # 执行反编译命令，输出到 py 文件
    result = subprocess.run(
        ["decompyle3", target_pyc],
        capture_output=True,
        encoding="utf-8"
    )
    # 把反编译结果写入文件
    with open(output_py, 'w', encoding='utf-8') as f:
        f.write(result.stdout)
    
    if os.path.getsize(output_py) > 0:
        print(f"✅ 反编译成功！生成文件：{output_py}")
        print("📌 打开这个文件即可查看核心Python代码！")
    else:
        print("⚠️ 反编译结果为空，尝试用 pycdc 工具（下一步）")
except Exception as e:
    print(f"❌ 反编译出错：{e}")
    print("💡 请先执行：pip install decompyle3 --upgrade")
input("按回车退出...")