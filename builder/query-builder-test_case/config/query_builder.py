from __future__ import annotations

from dataclasses import dataclass

from .builder import Builder


@dataclass
class Query:
    select: str
    from_: str
    where: str
    join: str
    order_by: str
    group_by: str

    @staticmethod
    def builder() -> QueryBuilder:
        return Query.QueryBuilder()

    class QueryBuilder(Builder["Query"]):
        def __init__(self):
            self._instance = Query(None, None, None, None, None, None)

        def with_select(self, select: str) -> Query.QueryBuilder:
            self._instance.select = select
            return self

        def with_from(self, from_: str) -> Query.QueryBuilder:
            self._instance.from_ = from_
            return self

        def with_where(self, where: str) -> Query.QueryBuilder:
            self._instance.where = where
            return self

        def with_join(self, join: str) -> Query.QueryBuilder:
            self._instance.join = join
            return self

        def with_order_by(self, order_by: str) -> Query.QueryBuilder:
            self._instance.order_by = order_by
            return self

        def with_group_by(self, group_by: str) -> Query.QueryBuilder:
            self._instance.group_by = group_by
            return self

        def build(self) -> Query:
            return self._instance
