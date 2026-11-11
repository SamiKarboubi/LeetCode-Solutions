<h2><a href="https://leetcode.com/problems/valid-anagram/">Valid Anagram</a></h2>

<p>Given two strings <code>s</code> and <code>t</code>, return <code>true</code> if <code>t</code> is an <span data-keyword="anagram">anagram</span> of <code>s</code>, and <code>false</code> otherwise.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">s = &quot;anagram&quot;, t = &quot;nagaram&quot;</span></p>

<p><strong>Output:</strong> <span class="example-io">true</span></p>
</div>

<p><strong class="example">Example 2:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">s = &quot;rat&quot;, t = &quot;car&quot;</span></p>

<p><strong>Output:</strong> <span class="example-io">false</span></p>
</div>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= s.length, t.length &lt;= 5 * 10<sup>4</sup></code></li>
	<li><code>s</code> and <code>t</code> consist of lowercase English letters.</li>
</ul>

<p>&nbsp;</p>
<p><strong>Follow up:</strong> What if the inputs contain Unicode characters? How would you adapt your solution to such a case?</p>


## Approaches

- **solution** (python) - [solution.py](solution.py) - 23 ms, 12.7 MB - Only submission.
- **hash-map-decrement** (python3) - [hash-map-decrement.py](hash-map-decrement.py) - 15 ms, 19.4 MB - Only version of the single hash map counted for s and decremented by t approach.
- **set-count-compare** (python3) - [set-count-compare.py](set-count-compare.py) - 0 ms, 19.6 MB - Only version of the per-distinct-character str.count comparison approach.
- **two-hash-maps** (python3) - [two-hash-maps.py](two-hash-maps.py) - 11 ms, 19.2 MB - Same two-counter approach with equal runtime, but 2193865057 is cleaner without the unused n_s/n_t variables and is the most recent.
