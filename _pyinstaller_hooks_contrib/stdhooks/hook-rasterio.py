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

from PyInstaller.compat import is_win
from PyInstaller.utils.hooks import collect_data_files, is_module_satisfies

# The _io extension imports sample and vrt, and _warp imports _features.
hiddenimports = ['rasterio.sample', 'rasterio.vrt', 'rasterio._features']

# The _base extension imports serde starting with rasterio 1.4.4.
if is_module_satisfies('rasterio >= 1.4.4'):
    hiddenimports.append('rasterio.serde')

# Wheels bundle GDAL and PROJ data.
datas = collect_data_files('rasterio', includes=['gdal_data/**', 'proj_data/**'])

# Windows wheels ship their DLLs in a sibling rasterio.libs directory.
if is_win and is_module_satisfies('PyInstaller >= 5.6'):
    from PyInstaller.utils.hooks import collect_delvewheel_libs_directory
    datas, binaries = collect_delvewheel_libs_directory('rasterio', datas=datas)
