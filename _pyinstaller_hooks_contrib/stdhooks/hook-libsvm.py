# ------------------------------------------------------------------
# Copyright (c) 2026 PyInstaller Development Team.
#
# This file is distributed under the terms of the GNU General Public
# License (version 2.0 or later).
#
# The full license is available in LICENSE, distributed with
# this software.
#
# SPDX-License-Identifier: GPL-2.0-or-later
# ------------------------------------------------------------------

# The `libsvm-official` package ships its shared library as `libsvm/clib.<python-tag>.<ext>` (built as a Python
# extension), but loads it via `ctypes.CDLL` from `libsvm.svm` instead of importing it. Therefore, PyInstaller does not
# see the import, and the library needs to be collected as a hidden import.
hiddenimports = ['libsvm.clib']
