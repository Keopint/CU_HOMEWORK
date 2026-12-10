@echo off
REM =======================================================
REM Script to run the configuration language translator.
REM Usage: run.bat <path_to_output_xml>
REM Example: run.bat output.xml < examples\domain1_server.conf
REM =======================================================

IF "%~1"=="" (
    echo Error: Output file path is required.
    echo Usage: %0 ^<output_file.xml^>
    echo Example: %0 result.xml ^< examples\domain1_server.conf
    exit /b 1
)

python src\main.py --output "%~1"

IF %ERRORLEVEL% NEQ 0 (
    echo.
    echo [ERROR] Execution failed with code %ERRORLEVEL%.
    exit /b %ERRORLEVEL%
)

echo.
echo [SUCCESS] Configuration successfully translated to %~1