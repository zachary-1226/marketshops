#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys

def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    
    # 终端输出本地化：在执行 runserver 启动本地服务时打印 Zachary 的专属中文提示
    if len(sys.argv) > 1 and sys.argv[1] == 'runserver':
        print("\n==================================================")
        print("Zachary 的本地服务已启动，一切正常...")
        print("==================================================\n")
        
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()
