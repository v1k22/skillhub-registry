---
metadata:
  name: "job-feed-pagination"
  version: "1.0.0"
  description: "Test a job feed for duplicate posting IDs, repeated cursors and premature stops across pages."
  category: "data-engineering"
  tags: ["pagination", "nodejs", "data-quality", "job-feeds"]
  author: "thejobsapi"
  difficulty: "beginner"
  estimated_time: "5 minutes"
---

# Test job feed pagination

## Overview

A job board can show the same results twice even when every request succeeds. Check the feed before changing the page cache or the Load more button.

## Task Description

Read up to three pages from a public sample. Track the job IDs and the cursors separately. Report the first page that breaks either check.

## Prerequisites

Use Node.js 22 or later. The live example reads the daily US sample from The [Jobs API](https://thejobsapi.com). It needs internet access and no API key. Only the page size and cursor leave your machine.

## Steps

### 1. Create a page checker

Save this as `check.mjs` in a temporary directory.

```js
import assert from 'node:assert/strict'

function checkPage({ jobs, next_cursor: cursor }, page, ids, cursors) {
  assert.ok(Array.isArray(jobs) && jobs.length <= 3, 'Invalid page ' + page)
  for (const job of jobs) {
    assert.ok(job.id != null && String(job.id).trim(), 'Missing ID on page ' + page)
    const id = String(job.id)
    assert.ok(!ids.has(id), 'Duplicate ID on page ' + page)
    ids.add(id)
  }
  if (cursor == null || cursor === '') return null
  assert.equal(typeof cursor, 'string')
  assert.ok(!cursors.has(cursor), 'Repeated cursor on page ' + page)
  cursors.add(cursor)
  return cursor
}

if (process.argv.includes('--test')) {
  const run = data => checkPage(data, 2, new Set(['1']), new Set(['a']))
  assert.throws(() => run({jobs: [{id: 1}]}), /Duplicate ID/)
  assert.throws(() => run({jobs: [], next_cursor: 'a'}), /Repeated cursor/)
  assert.equal(run({jobs: [{id: 2}], next_cursor: 'b'}), 'b')
  assert.equal(run({jobs: []}), null)
  console.log('Four offline checks passed')
} else {
  const ids = new Set()
  const cursors = new Set()
  const url = new URL('https://api.thejobsapi.com/v1/demo/jobs?limit=3')
  for (let page = 1; page <= 3; page++) {
    const res = await fetch(url, {signal: AbortSignal.timeout(10000), redirect: 'error'})
    assert.ok(res.ok, 'HTTP ' + res.status)
    const cursor = checkPage(await res.json(), page, ids, cursors)
    console.log({page, unique: ids.size, hasNext: cursor !== null})
    if (cursor === null) break
    url.searchParams.set('cursor', cursor)
  }
}
```

### 2. Exercise the failure cases

Run `node check.mjs --test`. The fixtures simulate a duplicate ID, a cursor loop, a short page that still has a next page and a terminal page.

### 3. Check the live feed

Run `node check.mjs`. Compare the page numbers and cumulative unique counts with the same query in your app. Keep the page size and all filters fixed.

## Expected Output

The offline command prints `Four offline checks passed`. With three full pages the unique count rises from 3 to 6 to 9. The sample changes daily, so avoid hardcoding specific job IDs.

## Troubleshooting

- Duplicate ID on page 2? Check whether the cache key includes the cursor.
- Repeated cursor? Pass the original value to URLSearchParams once. Pre-encoding it can change the request.
- Stopped early? A short page with a cursor still has a next page. If page one has no cursor, mark the transition untested.
- HTTP 429? Wait for the retry interval before starting again.

## Success Criteria

All four fixtures pass. At least one live page transition completes with distinct IDs and no cursor loop. Report only the pages checked. This short run cannot establish full feed coverage.

## Related Skills

Use the [ETL pipeline](etl-pipeline.md) skill when adding the check to an import job.

## References

[Public sample](https://api.thejobsapi.com/v1/demo/jobs?limit=3)
