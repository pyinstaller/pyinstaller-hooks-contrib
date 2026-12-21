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

# Country and financial market modules are loaded lazily by name (`holidays.registry.EntityLoader`), and recent
# versions also load `calendars` and `groups` modules lazily (module-level `__getattr__`). The `holidays.countries`
# and `holidays.financial` packages are not imported statically by older versions, and recent versions reference
# the lazily-loaded modules only from `if TYPE_CHECKING:` blocks. Collect all submodules to cover all of these.
hiddenimports = collect_submodules('holidays')

# Holiday name translations (`holidays/locale/<lang>/LC_MESSAGES/<code>.mo`) are loaded via `gettext.translation`;
# without them, requesting a non-default language (the `language` argument) raises `FileNotFoundError`.
datas = collect_data_files('holidays')
