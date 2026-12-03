# ------------------------------------------------------------------
# Copyright (c) 2020 PyInstaller Development Team.
#
# This file is distributed under the terms of the GNU General Public
# License (version 2.0 or later).
#
# The full license is available in LICENSE, distributed with
# this software.
#
# SPDX-License-Identifier: GPL-2.0-or-later
# ------------------------------------------------------------------

# Hook for https://pypi.org/project/pyarrow/

from PyInstaller import compat
from PyInstaller.utils.hooks import collect_submodules, collect_data_files, collect_dynamic_libs, is_module_satisfies

hiddenimports = collect_submodules('pyarrow', filter=lambda x: "tests" not in x)
datas = collect_data_files('pyarrow')
binaries = collect_dynamic_libs('pyarrow')

if compat.is_win and is_module_satisfies('pyarrow >= 20.0.0'):
    if is_module_satisfies('PyInstaller >= 5.6'):
        from PyInstaller.utils.hooks import collect_delvewheel_libs_directory
        datas, binaries = collect_delvewheel_libs_directory("pyarrow", datas=datas, binaries=binaries)
