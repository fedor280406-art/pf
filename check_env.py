import sys
import subprocess

def check_package(package):
    try:
        __import__(package)
        return True
    except ImportError:
        return False

print("🔍 Проверка окружения...")
print("=" * 50)

packages = [
    ('playwright', '1.40.0'),
    ('selenium', '4.15.0'),
    ('pandas', '2.1.0'),
    ('numpy', '1.24.0'),
    ('aiohttp', '3.9.0'),
]

all_ok = True
for package, expected_version in packages:
    if check_package(package):
        try:
            version = __import__(package).__version__
            status = "✅"
            if version != expected_version:
                status = "⚠️ "
        except:
            version = "unknown"
            status = "✅"
        print(f"{status} {package}: {version}")
    else:
        print(f"❌ {package}: НЕ УСТАНОВЛЕН")
        all_ok = False

print("=" * 50)
if all_ok:
    print("✅ Все пакеты установлены")
else:
    print("❌ Некоторые пакеты не установлены")
