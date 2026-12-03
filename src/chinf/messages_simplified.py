# -*- coding: utf-8 -*-
# Python

"""Copyright (c) Alexander Fedotov.
This source code is licensed under the license found in the
LICENSE file in the root directory of this source tree.
"""
from .utils import (query,
                    decode,
                    default_model,
                    get_function,
                    get_func_args,
                    call_function)


def message(messages=None, instructions=None, tools=None, **kwargs):
    """ A messages (Anthropic) API
        https://platform.cheaperinference.com/docs#messages-api
    """
    # contents can come in kwards or as an argument
    messages            = kwargs.get('messages', messages)

    payload = {
        'model':                    kwargs.get('model', default_model),
        'system':                   kwargs.get('system', instructions),
        'messages':                 kwargs.get('messages', messages),
        'output_config':            kwargs.get('output_config',{'effort': 'high'}),
        'thinking':                 kwargs.get('thinking', {
                                                            'type': 'enabled',
                                                            'budget_tokens': 10000,
                                                            }),
        'tool_choice':              kwargs.get('tool_choice', {'type': 'auto', 'disable_parallel_tool_use': False}),
        'max_tokens':               kwargs.get('max_tokens', 4096),
        'prompt_truncate_len':      kwargs.get('prompt_truncate_len', 100000),
        'n':                        kwargs.get('n', 1),
        'top_p':                    kwargs.get('top_p', 0.9),
        'top_k':                    kwargs.get('top_k', 10),
        'stream':                   False
    }

    result = query(payload, '/messages')
    completion_message = result.get('content', {})
    thoughts, text, _ = decode(completion_message)

    return thoughts, text


if __name__ == '__main__':
    ...
