#define MyAppName "TodoApp"
#define MyAppVersion "1.0"
#define MyAppPublisher "MrAlienX"
#define MyAppURL "https://www.mralienx.com"
#define MyAppExeName "TodoApp.exe"
#define LicenseFilePath "C:\Users\Lenovo\Desktop\ToDo App\license.txt"  ; Change if your license file is elsewhere

[Setup]
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
AppPublisherURL={#MyAppURL}
DefaultDirName={autopf}\{#MyAppName}
OutputDir=C:\Users\Lenovo\Desktop\ToDo App\dist
OutputBaseFilename=TodoApp_Installer
SetupIconFile=C:\Users\Lenovo\Desktop\ToDo App\app.ico
SolidCompression=yes
WizardStyle=modern
LicenseFile={#LicenseFilePath}
Uninstallable=yes
DisableProgramGroupPage=no
ChangesAssociations=no
ArchitecturesAllowed=x64
ArchitecturesInstallIn64BitMode=x64

[Files]
Source: "C:\Users\Lenovo\Desktop\ToDo App\dist\{#MyAppExeName}"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "{cm:LaunchProgram,{#MyAppName}}"; Flags: nowait postinstall skipifsilent
