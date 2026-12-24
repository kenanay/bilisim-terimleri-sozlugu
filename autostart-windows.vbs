Set WshShell = CreateObject("WScript.Shell")
' Uygulama klasörünün tam yolunu buraya yazın
AppPath = "C:\path\to\Bilisim_Terimleri_Portable"
WshShell.Run "cmd /c cd /d """ & AppPath & """ && Start-Windows.cmd", 0, False

' Kurulum:
' 1. AppPath değişkenini uygulamanın gerçek yolu ile değiştirin
' 2. Bu dosyanın kısayolunu oluşturun (sağ tık > Kısayol oluştur)
' 3. Kısayolu şu klasöre taşıyın:
'    Windows + R > shell:startup > Enter
' 4. Veya kısayolu şuraya kopyalayın:
'    %APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\
