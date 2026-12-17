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

# `pyvis.network.Network` loads its jinja2 HTML templates from `pyvis/templates`, and copies the JavaScript/CSS
# resources from `pyvis/templates/lib` when `cdn_resources='local'` is used.
datas = collect_data_files('pyvis', subdir='templates')
