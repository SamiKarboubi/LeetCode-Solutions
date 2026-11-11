<h2><a href="https://leetcode.com/problems/longest-common-prefix/">Longest Common Prefix</a></h2>

<p>Write a function to find the longest common prefix string amongst an array of strings.</p>

<p>If there is no common prefix, return an empty string <code>&quot;&quot;</code>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> strs = [&quot;flower&quot;,&quot;flow&quot;,&quot;flight&quot;]
<strong>Output:</strong> &quot;fl&quot;
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> strs = [&quot;dog&quot;,&quot;racecar&quot;,&quot;car&quot;]
<strong>Output:</strong> &quot;&quot;
<strong>Explanation:</strong> There is no common prefix among the input strings.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= strs.length &lt;= 200</code></li>
	<li><code>0 &lt;= strs[i].length &lt;= 200</code></li>
	<li><code>strs[i]</code> consists of only lowercase English letters if it is non-empty.</li>
</ul>


## Approaches

- **horizontal-scanning** (python3) - [horizontal-scanning.py](horizontal-scanning.py) - 3 ms, 19.4 MB - Only version of the approach that shrinks a running prefix against each string in turn.
- **vertical-scanning** (python3) - [vertical-scanning.py](vertical-scanning.py) - 0 ms, 19.1 MB - Both scan characters column by column with the same complexity and equal runtime; 2193884016 is cleaner, returning a direct slice without accumulating a result string.
