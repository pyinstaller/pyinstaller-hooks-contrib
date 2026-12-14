# ------------------------------------------------------------------
# Copyright (c) 2025 PyInstaller Development Team.
#
# This file is distributed under the terms of the GNU General Public
# License (version 2.0 or later).
#
# The full license is available in LICENSE, distributed with
# this software.
#
# SPDX-License-Identifier: GPL-2.0-or-later
# ------------------------------------------------------------------

from PyInstaller.utils.hooks import collect_submodules
from PyInstaller import isolated

hiddenimports = collect_submodules('fsspec')


# Collect all available protocol modules; some of them are outside of the fsspec package.
@isolated.decorate
def _get_working_fsspec_protocol_modules():
    import fsspec

    protocol_modules = []
    for protocol in fsspec.available_protocols():
        try:
            fs_class = fsspec.get_filesystem_class(protocol)
            protocol_modules.append(fs_class.__module__)
        except ImportError:
            pass
        except Exception:
            # Work around for fsspec/filesystem_spec#1805
            pass

    return sorted(protocol_modules)


hiddenimports += _get_working_fsspec_protocol_modules()
