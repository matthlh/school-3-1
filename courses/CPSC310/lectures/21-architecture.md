# CPSC 310 — Lec 21 (Thu Nov 26) — Architecture: Designing for Qualities

Matt was absent, so nothing on this page comes from class. The lecture notes follow [12b-arch.pdf](https://ubccpsc.github.io/310/26w1/lectures/12b-arch.pdf) (17 slides, titled "Designing for Qualities"). The reader has no chapter on designing for qualities. The closest title is [REST Architecture](https://ubccpsc.github.io/310/textbook/3-software-design/rest/), which covers the HTTP request and response cycle and the status codes this deck's second design relies on. The deck builds on the non-functional requirements of [lecture 20](20-non-functional-requirements.md). See "Lec 21" in the [question bank](../02-questions.md).

## Learning goals
- Explain how non-functional requirements lead to particular designs.
- Identify the trade-offs a design makes between security, reliability, performance and usability.

## Qualities drive design

### Examples from the term (slide 3)
- Testability led to passing dependencies in, as in lectures 5 and 6.
- Extensibility led to refactoring and design patterns, as in lectures 3 to 10.
- This lecture designs for usability, fault tolerance and durability, and performance.

### Two views of a design (slides 4 to 6)

| View | Made of | Meaning |
|---|---|---|
| **Static view** | **Modules** joined by **dependencies** | A module is a unit of code: a file, a class or a namespace. A dependency is one module using another, such as an import or a function call. |
| **Dynamic view** | **Components** joined by **connectors** | A component is a piece of the running system with one responsibility and its own state, used only through its interface. A connector is how components interact at run time: a call, a read or a write. |

- The static view is the code as written. The dynamic view is the system as it runs.

### A dynamic view of the scheduler (slide 7)
- The components are Client, Routes, Scheduler and Store.
    - Routes handle HTTP.
    - Scheduler assigns rooms.
    - Store keeps schedules on disk.
- The arrows are connectors. Here they trace the path one request takes through the whole system.

### Trade-offs (slide 8)
- Qualities compete for time and the user's attention, as in lecture 20: security and usability, performance and security, durability and privacy.
- Some qualities help each other. Faster requests are also a better user experience, so performance and usability go together.

## Performance against durability: a cache

### The two requirements (slide 9)
- Performance: `GET /schedules` responds in under 10 ms.
- Durability: a schedule that was saved appears afterwards. Data reflects every operation that succeeded.
- In the first design Routes reads the Store on disk for every request, which is too slow.

### The cache (slide 10)
- Schedules are read far more often than they are updated.
- So the disk does not need to be read every time. A **cache** keeps a copy of the schedules in memory.
- The new path is Client, Routes, Cache, Store. The cache goes to the disk only after a schedule is updated.
- The disk stays the real record, so durability holds as long as the copy is refreshed after every write.
- Slides 11 and 12 point to outside examples: content delivery networks as caching in the wild, and a catalogue of cloud architecture patterns.

```ts
class CachedStore implements ScheduleStore {
	private copy: Schedule[] | undefined;
	constructor(private disk: ScheduleStore) {}
	all(): Schedule[] {
		if (this.copy === undefined) this.copy = this.disk.all();
		return this.copy;
	}
	save(s: Schedule): void {
		this.disk.save(s);
		this.copy = undefined;
	}
}
```

- The code is mine. The deck shows the cache only as a box in the diagram.

## Performance when the work is slow: respond early

### Work that does not fit in one request (slides 13 and 14)
- A cache helps once the data exists. Building a timetable takes time before there is anything to cache.
- HTTP is request and response: the client waits with a connection open until the server answers.
- Browsers and load balancers give up after a timeout, often 30 to 60 seconds.
- A client that gives up and tries again starts the work again.
- The fix: accept the request with **202 Accepted** and an id, and let the client GET that id to check on it.

### The design (slide 15)
1. The client sends a PUT. Routes adds the id to a **pending set** in memory.
2. Routes starts the Scheduler without waiting for it and answers 202 straight away.
3. When the Scheduler finishes, it writes the schedule to the Store on disk and removes the id from the pending set.
4. The client sends a GET for the id. Routes checks whether it is still pending, or reads the finished schedule.

### The side effect on durability (slide 16)

| Test | Before | After |
|---|---|---|
| A huge schedule | Fails | Passes |
| A restart while it is being built | Passes | Fails |

- The design for performance had a side effect on durability.
- It forced a decision about where the pending state lives, and the first design keeps it in memory.
- The Store on disk survives a restart. The pending set in memory is lost.

## Designing for qualities

### The lessons (slide 17)
- Each design met one scenario and failed the other. The hard part is fixing one without breaking the other.
- The first fix you think of usually trades one quality for the other.
- Better options often change when or where the work happens: earlier, less often, or closer to the user.
- Whether two qualities conflict depends on the designs you have thought of. Look for more options before deciding something cannot be done.
- When they really do conflict, the stakeholder decides. Your job is to say clearly what each option gives up.

## Clarifications
- The deck stops at the failed restart test and does not give the fix. My reading of slide 17 is to move the pending state to where it survives: write a "pending" record to the Store on disk before answering 202, and on start-up restart any job still marked pending. That changes where the state lives, which is one of the slide's suggested moves.
- Slide 5 is a picture with no text, probably a static-view diagram of the same system.
- Slide 2 lists security and reliability among the goals, but the deck's worked designs are about performance and durability only.
