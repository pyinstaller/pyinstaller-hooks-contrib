#-----------------------------------------------------------------------------
# Copyright (c) 2005-2020, PyInstaller Development Team.
#
# This file is distributed under the terms of the Apache License 2.0
#
# The full license is available in LICENSE, distributed with
# this software.
#
# SPDX-License-Identifier: Apache-2.0
#-----------------------------------------------------------------------------

# 'traitlets' uses module 'inspect' from default Python library to inspect
# source code of modules. However, frozen app does not contain source code
# of Python modules.
#
# hook-IPython depends on module 'traitlets'.

def _pyi_rthook():
    try:
        import traitlets.traitlets
    except ImportError:
        return

    # Contemporary versions of traitlets (from v5.10.0 on) do not have the deprecation warning (that tried to look up
    # the source of the caller) anymore.
    if not hasattr(traitlets.traitlets, '_deprecated_method'):
        return

    def _disabled_deprecation_warnings(method, cls, method_name, msg):
        pass

    traitlets.traitlets._deprecated_method = _disabled_deprecation_warnings


_pyi_rthook()
del _pyi_rthook
