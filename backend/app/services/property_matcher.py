from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.property import Property, PropertyStatus, PropertyType
from app.models.lead import Lead

class PropertyMatcher:
    def __init__(self, db: AsyncSession, tenant_id):
        self.db, self.tenant_id = db, tenant_id

    async def find_matches(self, lead: Lead, limit: int = 5) -> list[dict]:
        stmt = select(Property).where(
            Property.tenant_id == self.tenant_id,
            Property.status == PropertyStatus.ACTIVE,
        )
        if lead.property_type:
            try: stmt = stmt.where(Property.property_type == PropertyType(lead.property_type))
            except ValueError: pass
        if lead.preferred_location:
            stmt = stmt.where(
                Property.location_society.ilike(f"%{lead.preferred_location}%")
                | Property.location_city.ilike(f"%{lead.preferred_location}%")
            )
        if lead.budget_max:
            stmt = stmt.where(Property.price <= lead.budget_max * 1.10)

        result = await self.db.execute(stmt.limit(50))
        candidates = result.scalars().all()

        scored = [{"p": p, "s": self._score(p, lead)} for p in candidates]
        scored.sort(key=lambda x: x["s"], reverse=True)

        return [{
            "property_id": str(i["p"].id),
            "title": i["p"].title,
            "price": i["p"].price,
            "location": i["p"].location_society or i["p"].location_city,
            "size": f"{i['p'].size_value or '?'} {i['p'].size_unit or ''}",
            "match_score": round(i["s"], 2),
            "is_verified": bool(i["p"].is_price_confirmed and i["p"].is_availability_confirmed),
        } for i in scored[:limit]]

    def _score(self, p, lead) -> float:
        s = 50.0
        if lead.budget_max and p.price <= lead.budget_max: s += 20
        if lead.size_value and p.size_value:
            diff = abs(p.size_value - lead.size_value) / max(lead.size_value, 1)
            s += max(0, 15 * (1 - diff))
        if p.is_price_confirmed: s += 8
        if p.is_availability_confirmed: s += 7
        return s
