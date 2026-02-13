import os
import struct


# 专门修复 sm_v3.pyc 的文件头（Python 3.10 适配）
def fix_pyc_header():
    target_pyc = "sm_v3.pyc"  # 固定为你的核心文件，不用改
    if not os.path.exists(target_pyc):
        print(f"❌ 没找到 {target_pyc}，请确认文件在当前文件夹！")
        input("按回车退出...")
        return

    # 生成正常的Python 3.10 pyc文件，提取合法头部
    test_py = "temp_fix.py"
    with open(test_py, 'w', encoding='utf-8') as f:
        f.write("print('修复pyc头成功')")

    # 编译生成正常pyc
    os.system(f"python -m py_compile {test_py}")
    normal_pyc_path = f"__pycache__/{test_py[:-3]}.cpython-310.pyc"

    # 读取正常pyc的前16字节头部
    with open(normal_pyc_path, 'rb') as f:
        valid_header = f.read(16)

    # 替换 sm_v3.pyc 的前16字节
    with open(target_pyc, 'rb+') as f:
        f.seek(0)
        f.write(valid_header)

    # 清理临时文件
    os.remove(test_py)
    os.remove(normal_pyc_path)
    os.rmdir("__pycache__")

    print(f"✅ {target_pyc} 文件头修复完成！")
    input("按回车继续...")


if __name__ == "__main__":
    fix_pyc_header()