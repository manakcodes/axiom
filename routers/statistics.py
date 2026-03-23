from time import time
from typing import List
from fastapi import APIRouter, Body, Path
from starlette.status import HTTP_200_OK
from ..schema.api_response import API_RESPONSE
from ..utility.statistics_utility import get_statistical_param

STATISTICS_ROUTER = APIRouter(prefix="/statistics", tags=["STATISTICS"])

VALID_PARAMS = (
    "mean",
    "mode",
    "median",
    "range",
    "standard_deviation",
    "variance",
    "statistical_summary",
)

@STATISTICS_ROUTER.post("/{statistical_parameter}/", status_code=HTTP_200_OK)
async def statistical_router(
    statistical_parameter: str        = Path(...),
    dataset               : List[float] = Body(...),
):
    norm_param = statistical_parameter.strip().casefold()

    if norm_param not in VALID_PARAMS:
        return API_RESPONSE(
            data          = [None],
            status        = "FAILURE",
            code          = 400,
            error_message = f"INVALID PARAMETER: {statistical_parameter}",
            message       = f"SUPPORTED PARAMETERS: {list(VALID_PARAMS)}",
            execution_time= time(),
        )

    if len(dataset) == 0:
        return API_RESPONSE(
            data          = [None],
            status        = "FAILURE",
            code          = 400,
            error_message = "EMPTY DATASET",
            message       = "DATASET MUST CONTAIN AT LEAST ONE VALUE",
            execution_time= time(),
        )

    return API_RESPONSE(
        data          = [get_statistical_param(dataset=dataset, parameter=norm_param)],
        status        = "SUCCESS",
        code          = 200,
        error_message = None,
        message       = f"USER REQUESTED FOR: {norm_param.upper()}",
        execution_time= time(),
    )