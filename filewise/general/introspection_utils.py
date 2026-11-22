#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Compatibility re-export. The implementation lives in paramlib."""

from paramlib.introspection_utils import (
    NAME_RESOLUTION_LIBRARIES,
    get_all_caller_args,
    get_all_func_args,
    get_attr_names,
    get_caller_args,
    get_caller_signature,
    get_func_args,
    get_func_name,
    get_func_signature,
    get_type_str,
    inspect_memory_usage,
)

__all__ = [
    "NAME_RESOLUTION_LIBRARIES",
    "get_all_caller_args",
    "get_all_func_args",
    "get_attr_names",
    "get_caller_args",
    "get_caller_signature",
    "get_func_args",
    "get_func_name",
    "get_func_signature",
    "get_type_str",
    "inspect_memory_usage",
]
