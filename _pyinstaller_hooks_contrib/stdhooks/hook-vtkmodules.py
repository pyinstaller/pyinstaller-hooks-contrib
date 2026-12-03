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

import os

from PyInstaller import compat
from PyInstaller.utils.hooks import is_module_satisfies


if compat.is_win and is_module_satisfies('PyInstaller >= 5.6'):
    from PyInstaller.utils.hooks import collect_delvewheel_libs_directory
    datas, binaries = collect_delvewheel_libs_directory("vtkmodules", libdir_name="vtk.libs")
    # For now, limit this only to msvcp140-xxx.dll, which might be shadowed by copies in other packages' .libs dir; the
    # Vtk DLLs are less likely to be shadowed, and should be included based on collected vtk modules.
    binaries = [entry for entry in binaries if os.path.basename(entry[0]).lower().startswith('msvcp')]
