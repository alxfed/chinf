# -*- coding: utf-8 -*-
# Python

"""Copyright (c) Alexander Fedotov.
This source code is licensed under the license found in the
LICENSE file in the root directory of this source tree.
"""
from .utils import (start_batch_query,
                    batch_query,
                    read_batch_result,
                    default_batch_model)
from time import sleep


def batch_request(batch=None, **kwargs):
    """ Batch query, waiting and cancellation."""
    payload = {
        "requests": batch
    }
    result, hdrs = start_batch_query(payload, **kwargs)
    if result:
        batchId = result['batchId']
        status = result['status']
        rawStatus = result['rawStatus']
        providerMetadata = result['providerMetadata']
    else:
        return '', ''

    while True:
        # Sleep a little bit
        try:
            sleep(30)
            count += 1
        except NameError:
            count = 1
        # Check status
        status, rawStatus = batch_status(batchid=batchId)
        if status == 'completed':
            result = read_batch_result(batchId=batchId)
            break
        if count == 60:
            result = [{'error_batchId': batchId}]

    return result

def batch_status(batchid):
    result = batch_query(batchId=batchid, url_suffix='/status')
    return result['status'], result['rawStatus']

def cancel_batch(batchid):
    result = batch_query(batchId=batchid, url_suffix='/cancel')
    return result['status'], result['rawStatus']

if __name__ == "__main__":
    ...
