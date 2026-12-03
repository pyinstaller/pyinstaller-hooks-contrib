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

from PyInstaller import compat
from PyInstaller.utils.hooks import is_module_satisfies

# Starting with ml-types v0.6.0, the Windows PyPI wheels use delvewheel; explicitly collect the .libs directory to
# ensure that the DLLs are collected even if they are shadowed from binary dependency analysis by a different package.
if compat.is_win and is_module_satisfies("ml-dtypes >= 0.6.0"):
    if is_module_satisfies("PyInstaller >= 5.6"):
        from PyInstaller.utils.hooks import collect_delvewheel_libs_directory
        datas, binaries = collect_delvewheel_libs_directory("ml_dtypes")
