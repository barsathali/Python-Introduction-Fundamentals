from dataclasses import dataclass
from datetime import datetime, timedelta
from functools import total_ordering
from heapq import heappop, heappush

@dataclass(frozen=True)
class Registration:
    learner_id: str
    name: str
    course: str
    senior: bool
    registered_at: datetime
    score: int
    completed_courses: frozenset
    @property
    def duplicate_key(self):
        return self.learner_id.casefold(), self.course.casefold()

@total_ordering
@dataclass(frozen=True)
class RosterLearner:
    name: str
    course: str
    score: int
    def order_key(self):
        return self.course, -self.score, self.name.casefold()
    def __eq__(self, other):
        if not isinstance(other, RosterLearner): return NotImplemented
        return self.order_key() == other.order_key()
    def __lt__(self, other):
        if not isinstance(other, RosterLearner): return NotImplemented
        return self.order_key() < other.order_key()

MANDATORY_PREREQUISITES = frozenset({"Python Basics", "Programming Logic"})

def sample_registrations():
    rows = [
        ("L01","Asha","Python Advanced",True,0,92,{"Python Basics","Programming Logic"}),
        ("L02","Bala","Python Advanced",False,1,88,{"Python Basics"}),
        ("L03","Charan","Data Analytics",True,2,85,{"Python Basics","Programming Logic"}),
        ("L04","Divya","Python Advanced",True,3,95,{"Python Basics","Programming Logic"}),
        ("L05","Eshan","Data Analytics",False,4,91,{"Python Basics","Programming Logic"}),
        ("L06","Farah","Data Analytics",True,5,89,{"Python Basics","Programming Logic"}),
        ("L02","Bala","Python Advanced",False,6,88,{"Python Basics"}),
        ("L07","Gokul","Python Advanced",False,7,79,{"Programming Logic"}),
        ("L08","Hema","Data Analytics",True,8,94,{"Python Basics","Programming Logic"}),
        ("L09","Imran","Python Advanced",True,9,87,{"Python Basics","Programming Logic"}),
        ("L10","Jaya","Data Analytics",False,10,90,{"Python Basics","Programming Logic"}),
        ("L11","Kiran","Python Advanced",False,11,83,{"Python Basics","Programming Logic"})
    ]
    start = datetime(2026, 10, 14, 8, 0)
    return [Registration(i,n,c,s,start+timedelta(minutes=m),score,frozenset(done))
            for i,n,c,s,m,score,done in rows]

def remove_duplicates(registrations):
    seen = set()
    unique = []
    for r in registrations:
        if r.duplicate_key not in seen:
            seen.add(r.duplicate_key)
            unique.append(r)
    return unique, len(registrations)-len(unique)

def learner_batches(learners, batch_size):
    for start in range(0, len(learners), batch_size):
        yield learners[start:start+batch_size]

def main():
    registrations = sample_registrations()
    unique, removed = remove_duplicates(registrations)
    print(f"Registrations received: {len(registrations)}")
    print(f"Unique registrations: {len(unique)}")
    print(f"Duplicates removed: {removed}")

    waitlist = []
    for r in unique:
        heappush(waitlist, (0 if r.senior else 1, r.registered_at, r.learner_id, r))
    promoted = []
    print("\nWaitlist promotion order (senior first, then registration time):")
    while waitlist:
        r = heappop(waitlist)[-1]
        promoted.append(r)
        print(f"{'Senior' if r.senior else 'Regular':7} | {r.registered_at:%H:%M} | {r.learner_id} | {r.name}")

    roster = [RosterLearner(r.name,r.course,r.score) for r in unique]
    print("\nFinal roster (course, score desc, name):")
    for r in sorted(roster, key=lambda x: x.order_key()):
        print(f"{r.course} | {r.score:>2} | {r.name}")

    print("\nComparator-style total_ordering check:")
    divya = RosterLearner("Divya","Python Advanced",95)
    asha = RosterLearner("Asha","Python Advanced",92)
    print("Divya ranks before Asha:", divya < asha)

    print("\nLazy learner batches (size 4):")
    for number,batch in enumerate(learner_batches(promoted,4),start=1):
        print(f"Batch {number}: {[r.name for r in batch]}")

    print("\nPrerequisite eligibility:")
    for r in unique:
        missing = MANDATORY_PREREQUISITES - r.completed_courses
        if missing:
            print(f"{r.name}: Not eligible (missing: {', '.join(sorted(missing))})")
        else:
            print(f"{r.name}: Eligible")

if __name__ == "__main__":
    main()
