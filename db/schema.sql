-- The one table P1 needs: one row per call.
-- Run this once in the Neon SQL Editor (or later from the backend).

CREATE TABLE IF NOT EXISTS calls (
  id         SERIAL PRIMARY KEY,                  -- auto-increments: 1, 2, 3...
  caller     TEXT        NOT NULL,                -- who called, e.g. 'Asha'
  summary    TEXT        NOT NULL,                -- what the call was about
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()   -- filled in automatically
);

-- Optional: two sample rows so the page isn't empty at first.
-- INSERT INTO calls (caller, summary) VALUES
--   ('Asha', 'Wants a loan for her shop'),
--   ('Ravi', 'Asked about interest rates');
