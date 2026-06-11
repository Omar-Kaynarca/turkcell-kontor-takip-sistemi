import os
import sys
import json
from pathlib import Path

def create_windows_shortcut_simple():
    """Windows masaüstüne basit kısayol oluştur"""
    try:
        # Masaüstü yolunu bul
        desktop = Path.home() / "Desktop"
        
        if not desktop.exists():
            print(f"✗ Masaüstü bulunamadı: {desktop}")
            return False
        
        # Kısayol yolu
        shortcut_path = desktop / "Turkcell Kontor Takip.lnk"
        
        # Mevcut dizin
        script_dir = Path(__file__).parent.absolute()
        main_file = script_dir / "main.py"
        
        print(f"📁 Repository dizini: {script_dir}")
        print(f"📄 main.py dosyası: {main_file}")
        print(f"🖥️  Masaüstü: {desktop}")
        print(f"🔗 Kısayol: {shortcut_path}")
        
        # Kısayol URL'sini oluştur (Windows InternetShortcut)
        # .lnk dosyası yerine .url dosyası oluşturuyoruz (daha güvenilir)
        url_shortcut_path = desktop / "Turkcell Kontor Takip.url"
        
        url_content = f"""[InternetShortcut]
URL=python.exe "{main_file}"
WorkingDirectory={script_dir}
"""
        
        with open(url_shortcut_path, 'w', encoding='utf-8') as f:
            f.write(url_content)
        
        print(f"✓ Masaüstüne kısayol oluşturuldu!")
        print(f"📍 Dosya adı: Turkcell Kontor Takip.url")
        
        # Şimdi .lnk dosyasını oluşturmayı deneyelim
        try:
            import win32com.client
            
            shell = win32com.client.Dispatch("WScript.Shell")
            shortcut = shell.CreateShortcut(str(shortcut_path))
            shortcut.TargetPath = sys.executable
            shortcut.Arguments = str(main_file)
            shortcut.WorkingDirectory = str(script_dir)
            shortcut.Description = "Turkcell Kontor Takip Sistemi"
            shortcut.Save()
            
            print(f"✓ .lnk kısayol da oluşturuldu!")
            print(f"📍 Dosya adı: Turkcell Kontor Takip.lnk")
            
        except ImportError:
            print("\n⚠️  win32com yüklü değil, ama .url kısayolu oluşturuldu.")
            print("Eğer .lnk dosyası isterseniz, çalıştırın:")
            print("  pip install pywin32")
        
        return True
        
    except Exception as e:
        print(f"✗ Hata: {e}")
        import traceback
        traceback.print_exc()
        return False

def create_batch_file():
    """Uygulamayı çalıştıracak batch dosyası oluştur"""
    try:
        script_dir = Path(__file__).parent.absolute()
        batch_file = script_dir / "run.bat"
        
        batch_content = f"""@echo off
cd /d "{script_dir}"
python main.py
pause
"""
        
        with open(batch_file, 'w', encoding='utf-8') as f:
            f.write(batch_content)
        
        print(f"✓ {batch_file} dosyası oluşturuldu")
        
        # Masaüstüne batch dosyasının kısayolunu oluştur
        desktop = Path.home() / "Desktop"
        shortcut_path = desktop / "Turkcell Kontor Takip.lnk"
        
        try:
            import win32com.client
            shell = win32com.client.Dispatch("WScript.Shell")
            shortcut = shell.CreateShortcut(str(shortcut_path))
            shortcut.TargetPath = str(batch_file)
            shortcut.WorkingDirectory = str(script_dir)
            shortcut.Description = "Turkcell Kontor Takip Sistemi"
            shortcut.Save()
            
            print(f"✓ Masaüstüne .lnk kısayol oluşturuldu (run.bat için)")
            return True
        except:
            print("✗ .lnk oluşturulamadı, ama batch dosyası hazır")
            return False
        
    except Exception as e:
        print(f"✗ Hata: {e}")
        return False

def main():
    print("=" * 60)
    print("  Turkcell Kontor Takip Sistemi")
    print("  Masaüstü Kısayol Oluşturucu")
    print("=" * 60)
    print()
    
    # Önce batch dosyasını oluştur
    print("📝 Çalıştırılabilir batch dosyası oluşturuluyor...")
    create_batch_file()
    
    print()
    print("🔗 Masaüstü kısayolu oluşturuluyor...")
    create_windows_shortcut_simple()
    
    print()
    print("=" * 60)
    print("✓ İşlem tamamlandı!")
    print("=" * 60)
    print()
    print("💡 İpuçları:")
    print("1. Masaüstüne F5 tuşuna basıp sayfayı yenileyin")
    print("2. 'Turkcell Kontor Takip' kısayoluna çift tıklayın")
    print("3. Eğer yine görünmüyorsa, Dosya Yöneticisini açın:")
    print(f"   {Path.home() / 'Desktop'}")
    print()

if __name__ == "__main__":
    main()
    input("Çıkmak için Enter tuşuna basın...")
