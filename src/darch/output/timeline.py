from typing import List, Dict, Any, Optional
from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class TimelineItem:
    timestamp: datetime
    type: str # Decision | Anti-Decision
    subsystem: str
    title: str
    url: str
    constraint_level: str
    description: str # constraint
    rationale: str # counterfactual

@dataclass
class Timeline:
    items: List[TimelineItem] = field(default_factory=list)
    
    def by_subsystem(self) -> Dict[str, List[TimelineItem]]:
        groups = {}
        for item in self.items:
            sub = item.subsystem or "Uncategorized"
            if sub not in groups:
                groups[sub] = []
            groups[sub].append(item)
        return groups

def assemble_timeline(validated_decisions: List[Dict[str, Any]]) -> Timeline:
    """
    Assembles a sorted timeline from validated decision records.
    
    Rules:
    - Sort by timestamp
    - Group by subsystem (via Timeline class)
    - Preserve Decision vs Anti-Decision
    - Do NOT infer causality
    - Do NOT add summaries
    - Do NOT collapse items
    """
    items = []
    
    def parse_date(d):
        val = d.get('date') or d.get('created_at') or ''
        if isinstance(val, str):
            try:
                # Handle ISO format
                return datetime.fromisoformat(val.replace('Z', '+00:00'))
            except:
                return datetime.min
        if isinstance(val, datetime):
            return val
        return datetime.min

    sorted_decisions = sorted(
        validated_decisions, 
        key=parse_date
    )
    
    for d in sorted_decisions:
        ttype = d.get('type', 'Decision')
        # Normalize type formatting
        if ttype.lower() == 'anti-decision':
            ttype = 'Anti-Decision'
        else:
            ttype = 'Decision'

        items.append(TimelineItem(
            timestamp=parse_date(d),
            type=ttype,
            subsystem=d.get('subsystem', 'Uncategorized'),
            title=d.get('title', 'Unknown Title'),
            url=d.get('url', ''),
            constraint_level=d.get('constraint_level', 'L2'),
            description=d.get('constraint_phrase') or d.get('proposed_constraint') or '',
            rationale=d.get('constraint_test') or d.get('proposed_counterfactual') or ''
        ))
        
    return Timeline(items=items)
