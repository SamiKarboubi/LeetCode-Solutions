<h2><a href="https://leetcode.com/problems/generate-parentheses/">Generate Parentheses</a></h2>

<p>Given <code>n</code> pairs of parentheses, write a function to <em>generate all combinations of well-formed parentheses</em>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<pre><strong>Input:</strong> n = 3
<strong>Output:</strong> ["((()))","(()())","(())()","()(())","()()()"]
</pre><p><strong class="example">Example 2:</strong></p>
<pre><strong>Input:</strong> n = 1
<strong>Output:</strong> ["()"]
</pre>
<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= n &lt;= 8</code></li>
</ul>


## Approaches

- **backtracking-recursion** (python3) - [solution.py](solution.py) - 3 ms, 19.4 MB - Both use the same backtracking recursion with string concatenation and similar runtime; 1936982903 is cleaner, with a local result list, no dead act reassignment, and the most recent timestamp.
