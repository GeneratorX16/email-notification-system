Here’s a clean **Markdown document** you can keep as notes:

---

# Email Notification System – Design Review

## Initial Design by Me

![alt text](initial_db_design.png "Title")

## ❌ Mistakes in Current Architecture

### 1. Mixing Trigger and Job (Request vs Execution)

**What I did:**

* Used `triggers` table to represent both:

  * the request to send emails
  * the execution and status of sending

* I though jobs will be 100 percent successful and will update status in the trigger table itself, hence did not think of adding them to a new table 

**Why this is wrong:**

* Cannot handle partial success (some emails fail, others succeed)
* Cannot retry individual emails
* No fine-grained tracking

**Correct approach:**

* Separate into:

  * **Trigger** → represents the request
  * **Job** → represents a single unit of execution (per recipient)

---

### 2. Treating Multiple Recipients as One Unit

**What I did:**

* Stored recipient list in a single field (`recipient_list`)

**Why this is wrong:**

* Cannot track status per recipient
* Cannot retry specific failures
* One failure affects all recipients
* Not scalable for queue processing

**Correct approach:**

* Split recipients into **individual jobs**
* Each job handles **one recipient**

---

### 3. Incorrect Status Modeling

**What I did:**

* Stored `status` at trigger level

**Why this is wrong:**

* Cannot represent mixed outcomes (partial success/failure)
* Poor observability and debugging
* Misrepresents real system behavior

**Correct approach:**

* Store status at **job level**
* Trigger can optionally have derived/aggregate status

---

### 4. No Clear Queue Boundary

**What I did:**

* Did not clearly define what goes into the queue

**Why this is wrong:**

* Workers may depend heavily on DB reads
* Hard to reason about failures and retries
* Tight coupling between components

**Correct approach:**

* Queue should contain a **self-contained job payload**
* Worker should be able to process job independently

---

### 5. Tight Coupling Between Concepts

**What I did:**

* Combined templates, events, recipients, and execution logic into one structure

**Why this is wrong:**

* Hard to modify or extend system
* Changes ripple across components
* Violates separation of concerns

**Correct approach:**

* Clearly separate:

  * Templates (static)
  * Events (optional mapping)
  * Triggers (requests)
  * Jobs (execution)

---

### 6. Weak Event Modeling

**What I did:**

* Created `events` table without clear runtime purpose

**Why this is wrong:**

* Adds unnecessary abstraction
* May not be used meaningfully
* Increases confusion

**Correct approach:**

* Either:

  * Use events to map → templates
  * OR remove them until needed

---

### 7. No Retry / Failure Handling

**What I did:**

* Did not model retries or failure tracking

**Why this is wrong:**

* Failures are common in async systems
* System becomes unreliable without retries
* No way to recover from transient issues

**Correct approach:**

* Add:

  * `retry_count`
  * retry logic (with limits)
  * failure state

---

### 8. No Idempotency Consideration

**What I did:**

* No protection against duplicate job execution

**Why this is wrong:**

* Queues can deliver messages multiple times
* Can lead to duplicate emails being sent

**Correct approach:**

* Design jobs to be **idempotent**
* Use unique identifiers or deduplication strategies

---

### 9. Data Modeled for Convenience, Not Behavior

**What I did:**

* Simplified schema (combined fields, fewer tables)

**Why this is wrong:**

* Doesn’t reflect how the system behaves
* Breaks down when adding real-world complexity

**Correct approach:**

* Model based on:

  * execution flow
  * failure scenarios
  * scalability needs

---

## ✅ Correct Mental Model

> A trigger creates multiple independent jobs, and each job is processed, tracked, and retried separately.

---

## ✅ Ideal High-Level Flow

1. Trigger is created (request to send emails)
2. Recipients are split into individual jobs
3. Jobs are pushed to the queue
4. Worker processes one job at a time
5. Each job updates its own status (success/failure)
6. Retries happen at job level

---

## ✅ Key Design Principles Learned

* Separate **intent** from **execution**
* Design for **failure first**
* Keep jobs **small and independent**
* Track state at the **lowest meaningful level**
* Queues require **different thinking than CRUD systems**

---

This is now a solid foundation for building a proper async system.

![alt text](final_db_design_good.png "Title")

