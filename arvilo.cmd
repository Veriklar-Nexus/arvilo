@echo off
setlocal EnableExtensions DisableDelayedExpansion

rem Resolve the ARVILO project containing the terminal's current directory.
set "ARVILO_SEARCH=%CD%"

:ARVILO_FIND_PROJECT
if exist "%ARVILO_SEARCH%\arvilo.cmd" (
    for %%I in ("%ARVILO_SEARCH%\arvilo.cmd") do set "ARVILO_TARGET=%%~fI"
    goto ARVILO_DISPATCH
)

for %%I in ("%ARVILO_SEARCH%\..") do set "ARVILO_PARENT=%%~fI"
if /I "%ARVILO_PARENT%"=="%ARVILO_SEARCH%" goto ARVILO_NO_PROJECT
set "ARVILO_SEARCH=%ARVILO_PARENT%"
goto ARVILO_FIND_PROJECT

:ARVILO_DISPATCH
if /I not "%ARVILO_TARGET%"=="%~f0" (
    call "%ARVILO_TARGET%" %*
    exit /b %ERRORLEVEL%
)

rem The current project is this installation. Use its own launcher.
goto ARVILO_RUN_LOCAL

:ARVILO_NO_PROJECT
echo ARVILO could not identify a project from the current directory.
echo Open a terminal inside the ARVILO project you want to use, then retry.
exit /b 2

:ARVILO_RUN_LOCAL
chcp 65001 >nul
for %%I in ("%~dp0core\launcher\windows\arvilo.ps1") do set "ARVILO_LAUNCHER=%%~fI"

if not exist "%ARVILO_LAUNCHER%" (
    echo ARVILO launcher is not available yet: core\launcher\windows\arvilo.ps1
    echo The project entry point is present, but its launcher has not been migrated.
    exit /b 2
)

powershell.exe -NoLogo -NoProfile -NonInteractive -ExecutionPolicy Bypass -File "%ARVILO_LAUNCHER%" %*
exit /b %ERRORLEVEL%
