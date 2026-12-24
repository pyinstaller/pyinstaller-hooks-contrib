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

from PyInstaller.utils.hooks import collect_data_files, collect_submodules

# Cython extensions import other `dipy` modules (for example, `dipy.utils.fast_numpy`), which PyInstaller cannot see.
# The excluded packages contain no extensions; some of them depend on optional packages (`torch`, `tensorflow`, `fury`).
_EXCLUDED = {'conftest', 'nn', 'tests', 'viz', 'workflows'}
hiddenimports = collect_submodules('dipy', filter=lambda name: _EXCLUDED.isdisjoint(name.split('.')))

# Files in `dipy/data/files`; some of them (`repulsion724.npz`, for example) are read when `dipy.data` is imported.
datas = collect_data_files('dipy.data')
