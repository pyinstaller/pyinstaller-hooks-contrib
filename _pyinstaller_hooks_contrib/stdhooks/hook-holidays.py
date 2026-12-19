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

# Country and financial market modules are imported lazily by name (`holidays.registry.EntityLoader`); recent versions
# list them under `if TYPE_CHECKING:` blocks, but older versions do not reference them statically at all.
hiddenimports = collect_submodules('holidays.countries') + collect_submodules('holidays.financial')

# Holiday name translations (`holidays/locale/<lang>/LC_MESSAGES/<code>.mo`) are loaded via `gettext.translation`;
# without them, requesting a non-default language (the `language` argument) raises `FileNotFoundError`.
datas = collect_data_files('holidays')
