from wordcloud import WordCloud
import matplotlib.pyplot as plt

text = """
python data science python visualization data analysis python machine learning data python
"""

wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)

plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.show()