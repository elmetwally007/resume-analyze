# PyInstaller build recipe. Build with:  pyinstaller --noconfirm ResumeAnalyzer.spec
import sys
from PyInstaller.utils.hooks import collect_data_files

datas = [("assets", "assets"), ("resume_analyzer/data", "resume_analyzer/data")]
datas += collect_data_files("docx")          # Word default template
datas += collect_data_files("pdfminer")      # PDF font/cmap data

a = Analysis(
    ["run.py"],
    pathex=["."],
    datas=datas,
    excludes=["tkinter", "PySide6.QtWebEngineCore", "PySide6.QtWebEngineWidgets", "PySide6.Qt3DCore",
              "PySide6.QtQuick", "PySide6.QtQml", "PySide6.QtMultimedia", "PySide6.QtCharts",
              "PySide6.QtDataVisualization", "PySide6.QtPdf", "PySide6.QtBluetooth"],
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz, a.scripts, [],
    exclude_binaries=True,
    name="Resume Analyzer",
    icon="assets/icon.ico" if sys.platform == "win32" else None,
    console=False,
)
coll = COLLECT(exe, a.binaries, a.datas, name="Resume Analyzer")
