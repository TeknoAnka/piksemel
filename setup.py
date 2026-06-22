#!/usr/bin/python
# -*- coding: utf-8 -*-
#
# Copyright (C) 2006, TUBITAK/UEKAE
#
# This program is free software; you can redistribute it and/or modify it
# under the terms of the GNU General Public License as published by the
# Free Software Foundation; either version 2 of the License, or (at your
# option) any later version. Please read the COPYING file.
#

import sys
import os
import glob
import shutil
import subprocess
from distutils.core import setup, Extension
from distutils.command.install import install

version='1.3.1'

distfiles = """
    README
    setup.py
    src/iksemel.c
    src/iksemel.h
    src/pyiks.c
    tests/*.py
"""

if 'dist' in sys.argv:
    distdir = "piksemel-%s" % version
    list = []
    for t in distfiles.split():
        list.extend(glob.glob(t))
    if os.path.exists(distdir):
        shutil.rmtree(distdir)
    os.mkdir(distdir)
    for file_ in list:
        cum = distdir[:]
        for d in os.path.dirname(file_).split('/'):
            dn = os.path.join(cum, d)
            cum = dn[:]
            if not os.path.exists(dn):
                os.mkdir(dn)
        shutil.copy(file_, os.path.join(distdir, file_))
    os.popen("tar -czf %s %s" % ("piksemel-" + version + ".tar.gz", distdir))
    shutil.rmtree(distdir)
    sys.exit(0)

elif 'test' in sys.argv:
    fail = 0
    test_env = os.environ.copy()
    test_env["PYTHONPATH"] = os.path.abspath(os.path.dirname(__file__)) + os.pathsep + test_env.get("PYTHONPATH", "")
    for test in os.listdir("tests"):
        if test.endswith(".py"):
            if 0 != subprocess.call(["tests/" + test], env=test_env):
                fail += 1
                print(test, "failed!")
    if not fail:
        print("all tests passed :)")
        sys.exit(0)
    sys.exit(1)


class Install(install):
    def finalize_options(self):
        # NOTE: for LupuS distribution
        if os.path.exists("/etc/lupus-release"):
            self.install_platlib = '$base/lib/lupus'
            self.install_purelib = '$base/lib/lupus'
        install.finalize_options(self)
    
    def run(self):
        install.run(self)


setup(
    name='piksemel',
    version=version,
    ext_modules=[Extension('piksemel',
                            ['src/iksemel.c', 'src/pyiks.c'],
                            extra_compile_args=["-fvisibility=hidden"])],
    cmdclass = {
        'install' : Install
    }
)
