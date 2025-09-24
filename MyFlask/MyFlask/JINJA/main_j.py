from jinja2 import Template


sequence1 = [1, 2, 3, 4]
sequence2 = [1, 2, 3, 4]
sequence3 = [1, 2, 3, 4]
sequence4 = [1, 2, 3, 4]
sequence5 = [1, 2, 3, 4]

j = """
{% macro my_sum(numbers) %}
Sum is {{ numbers | sum }}
{% endmacro %}

{{ my_sum(s1) }}
{{ my_sum(s2) }}
{{ my_sum(s3) }}
{{ my_sum(s4) }}
{{ my_sum(s5) }}
"""

tm = Template(j)

print(tm.render(s1=sequence1, s2=sequence2, s3=sequence3, s4=sequence4, s5=sequence5))