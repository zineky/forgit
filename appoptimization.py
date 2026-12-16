# -*- mode: python ; coding: utf-8 -*-
"""
reactive_power_optimization.spec

Сборка .exe для программы многокритериальной оптимизации
потоков реактивной мощности.
"""

from PyInstaller.utils.hooks import collect_data_files, copy_metadata

# Все data-файлы pandapower (включая case33bw.json и другие JSON сетей)
pandapower_datas = collect_data_files('pandapower')

# Метаданные пакетов (dist-info) — нужны для importlib.metadata
metadata_datas = []
for pkg in ['moocore', 'pymoo', 'numpy', 'scipy', 'pandas',
            'matplotlib', 'networkx', 'tqdm', 'pandapower']:
    try:
        metadata_datas += copy_metadata(pkg)
    except Exception:
        pass

datas = pandapower_datas + metadata_datas


block_cipher = None


a = Analysis(
    ['reactive_power_optimization.py'],
    pathex=[],
    binaries=[],
    datas=datas,
    hiddenimports=[
        'pymoo',
        'pymoo.cython',
        'pymoo.cython.non_dominated_sorting',
        'pymoo.cython.non_dominated_sorting_mo',
        'pymoo.cython.hv',
        'pymoo.cython.hv_mo',
        'pymoo.cython.indicators',
        'pymoo.cython.indicators_mo',
        'pymoo.cython.misc',
        'pymoo.cython.misc_mo',
        'scipy.special._ufuncs_cxx',
        'scipy.special._cdflib',
        'scipy.special.cython_special',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='ReactivePowerOpt',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,          # UPX иногда ломает Cython-модули — отключаем
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)