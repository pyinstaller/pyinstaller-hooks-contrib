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

from PyInstaller.utils.hooks import collect_data_files

# Magika loads its ONNX model and configuration from data files inside the package (`magika/models` and
# `magika/config`); without them, `Magika()` raises `MagikaError: model dir not found`.
datas = collect_data_files('magika')
