from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GroupBy(str, Enum):
    QUEUE_ID = "QUEUE_ID"
    FLEET_ID = "FLEET_ID"
    JOB_ID = "JOB_ID"
    USER_ID = "USER_ID"
    USAGE_TYPE = "USAGE_TYPE"
    INSTANCE_TYPE = "INSTANCE_TYPE"
    LICENSE_PRODUCT = "LICENSE_PRODUCT"

    __str__ = str.__str__


GroupByOrStr: TypeAlias = Annotated[GroupBy | str, open_enum_validator(GroupBy)]
