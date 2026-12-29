; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{E40885F2-9B1A-5F11-936B-3E674EFE3400}
AppName=LED Basketball Advanced
AppVersion={#AppVersion}
AppVerName=LED Basketball Advanced {#AppVersion}
DefaultDirName={autopf}\LED Basketball Advanced
DefaultGroupName=LED Basketball Advanced
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDBasketballAdvancedSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDBasketballAdvanced.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDBasketballAdvanced\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Basketball Advanced"; Filename: "{app}\LEDBasketballAdvanced.exe"
Name: "{autodesktop}\LED Basketball Advanced"; Filename: "{app}\LEDBasketballAdvanced.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDBasketballAdvanced.exe"; Description: "&Play LED Basketball Advanced now"; Flags: nowait postinstall skipifsilent
