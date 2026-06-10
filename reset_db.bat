@echo off
REM Reset the SQLite database used by compare_printing_price
SETLOCAL
REM Ensure we're running from the script directory
PUSHD "%~dp0"

REM Prefer the project's virtualenv Python if present
IF EXIST ".venv\Scripts\python.exe" (
    SET "PYTHON=.venv\Scripts\python.exe"
) ELSE (
    WHERE py >NUL 2>&1
    IF ERRORLEVEL 0 (
        SET "PYTHON=py"
    ) ELSE (
        WHERE python >NUL 2>&1
        IF ERRORLEVEL 0 (
            SET "PYTHON=python"
        ) ELSE (
            ECHO Python not found in PATH.
            ECHO Activate your venv or install Python. Looked for .venv\Scripts\python.exe, py, python.
            POPD
            ENDLOCAL
            EXIT /B 1
        )
    )
)

if "%PYTHON%"=="" (
    echo No python executable selected.
) else (
    echo Running: "%PYTHON%" -m compare_printing_price reset --db data.db --reinit
    "%PYTHON%" -m compare_printing_price reset --db data.db --reinit
    echo Python exit code: %ERRORLEVEL%
)

echo Current directory: %CD%
echo Script directory: %~dp0
echo Press any key to continue . . .
pause >nul

POPD
ENDLOCAL
