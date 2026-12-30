# -*- mode: python ; coding: utf-8 -*-
# IPAM 단일 EXE 빌드 설정(build.bat이 사용).
#
# 실행 속도: onefile EXE는 실행할 때마다 묶인 파일을 임시 폴더에 풀어 놓는다. 쓰지 않는 것을 빼서
# 풀어 놓을 양을 줄인다(창이 뜨기까지 약 1.9초 → 1.3초, EXE 12.7MB → 10MB).
#   - Tcl/Tk 시간대·번역·데모 데이터(파일 수백 개): 이 프로그램은 Tcl 시계/번역을 쓰지 않음
#   - OpenSSL(libcrypto/libssl, 약 5.7MB): 인터넷 통신을 하지 않음. 해시(SHA-256 HMAC)는 파이썬 내장
#     구현으로 계산되며 결과는 같다(위변조 검사 결과 동일함을 확인).
import os

DROP_DATA = ("_tcl_data/tzdata", "_tcl_data/msgs", "_tk_data/msgs", "_tk_data/images", "_tk_data/demos")
DROP_BINARIES = ("libcrypto", "libssl")

a = Analysis(
    [os.path.join(SPECPATH, "ipmgr", "app.py")],
    pathex=[SPECPATH],
    excludes=["PIL", "numpy", "pandas", "lxml", "pytest", "pydoc", "doctest", "setuptools", "pkg_resources",
              "ssl", "_ssl", "_hashlib", "xmlrpc", "unittest"],
    noarchive=False,
    optimize=0,
)


def _keep_data(dest):
    d = dest.replace("\\", "/")
    return not any(d.startswith(p + "/") for p in DROP_DATA)


a.datas = [x for x in a.datas if _keep_data(x[0])]
a.binaries = [x for x in a.binaries if not os.path.basename(x[0]).lower().startswith(DROP_BINARIES)]
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="IPAM",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
)
