# -*- coding: utf-8 -*-
import xbmcvfs

SKIN_ID = 'skin.arctic.fuse.3'
RUNTIME_BASE = f'special://profile/addon_data/{SKIN_ID}/runtime'


def runtime_file(*parts):
    parts = [str(i).strip('/') for i in parts if i is not None and str(i) != '']
    return '/'.join([RUNTIME_BASE] + parts)


def first_existing(*paths):
    for path in paths:
        if path and xbmcvfs.exists(path):
            return path
    return next((i for i in paths if i), None)
