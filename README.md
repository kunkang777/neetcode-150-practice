# NeetCode 150 practice in Python

The 150 problems of the NeetCode 150 list, set up so you can practice on your own
computer. Each file has the question in plain words, a blank spot for your answer, tests
that run when you press Run, and a reference solution that is commented out.

You need [Python](https://www.python.org/downloads/) 3.8 or newer. There is nothing else
to install and no account to make.

## Get the files

Choose **Code > Download ZIP** at the top of this page and unzip it, or run:

```
git clone https://github.com/kunkang777/neetcode-150-practice.git
```

## How to use

1. In VS Code or another editor, open the folder.
2. Pick a topic folder. They follow the neetcode.io roadmap, and the files inside are
   numbered in the order of the NeetCode 150 list.
3. Open a problem, for example `01_Arrays_and_Hashing/01_0217-contains-duplicate.py`, and
   read the question at the top.
4. Replace `pass` with your answer where it says `write your answer here`.
5. Press Run, or run the file in a terminal:

```
python 01_Arrays_and_Hashing/01_0217-contains-duplicate.py
```

On a Mac or Linux the command may be `python3`.

You will see PASS or FAIL for each example. Once they all pass, more tests run by
themselves: edge cases, random inputs, and for most problems large inputs that catch slow
answers. They stop at the first failure and show you the input.

| Result | What it means |
|---|---|
| `FAIL` | Wrong answer, an error, or no answer after 10 seconds |
| `SLOW` | No answer after 10 seconds on a large input: look for a faster method |
| `SKIP` | Too many nested calls to test a large input here; your answer may still be fine |

Each topic folder has its own `_helpers.py` and `_tests` folder. Keep them there, or Run
won't work. The tests in `_tests` show the tricky cases, so don't look there if you want
to find those yourself.

## Check the reference solution

Select the commented lines between the two `REFERENCE SOLUTION` markers, uncomment them
(Ctrl+/ in VS Code, Cmd+/ on a Mac) and run the file again. The reference solution then
replaces your answer.

## Good to know

- The questions are explained in plain words. The original wording is at the links at the
  top of each file.
- The tests were written for practice and are not the sites' hidden tests. Submit on
  LeetCode or NeetCode to confirm an answer fully.
- All 150 reference solutions pass these tests on Python 3.8, 3.11, 3.12, 3.13 and 3.14 on
  Linux (checked December 2026). Windows and Mac have not been checked yet.

## Credit

The reference solutions come from
[neetcode-gh/leetcode](https://github.com/neetcode-gh/leetcode) and are used under its MIT
license, which is in `licenses/`. This is an independent project. It is not made or
endorsed by NeetCode or LeetCode.
