# Set 3 – Course Waitlist

- The heap tuple is `(seniority_rank, registration_time, learner_id, record)`. Senior learners have rank 0; earlier registrations are served first within each seniority group.
- A set tracks `(learner_id, course)` and retains the first registration. The program reports the duplicate count.
- Final roster key is course ascending, score descending, learner name ascending.
- `RosterLearner` demonstrates comparator-style ordering with `total_ordering`.
- `learner_batches()` is a generator that yields one batch at a time.
- Mandatory prerequisites are held in a `frozenset`; set difference identifies missing courses.
- The assignment gives no actual seat count or score rules; sample learners and scores are illustrative.
