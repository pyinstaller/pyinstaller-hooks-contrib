# ------------------------------------------------------------------
# Copyright (c) 2024 PyInstaller Development Team.
#
# This file is distributed under the terms of the GNU General Public
# License (version 2.0 or later).
#
# The full license is available in LICENSE, distributed with
# this software.
#
# SPDX-License-Identifier: GPL-2.0-or-later
# ------------------------------------------------------------------

from PyInstaller.utils.hooks import collect_data_files, collect_submodules, copy_metadata

# Collect icons from `resources`.
datas = collect_data_files('toga_cocoa')

# Collect metadata so that the backend can be discovered via `toga.backends` entry-point.
datas += copy_metadata("toga-cocoa")

# Starting with version 0.6.0, we need to collect all submodules; in previous versions, these modules were explicitly
# imported via now-removed `toga_cocoa.factory` module.
hiddenimports = collect_submodules('toga_cocoa')
