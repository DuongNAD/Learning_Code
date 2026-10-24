import pandas as pd

def homework(anime_data,metric_columns,n):
    ranks = anime_data[metric_columns].rank(ascending=False, method='first')
    labels = []
    for i in range(1,n+1):
        labels.append(f"Group {i}")

    anime_grouped = pd.qcut(ranks,q=n,labels=labels)
    total_metric = anime_data[metric_columns].sum()
    result = anime_data.groupby(anime_grouped)[metric_columns].sum() / total_metric

    return result
if __name__ == '__main__':
    anime_data_raw = pd.read_csv('data/anime.csv')
    columns_to_keep = ['MAL_ID', 'Name', 'Score', 'Type', 'Episodes',
    'Members', 'Completed', 'Watching', 'Dropped', 'Popularity']
    anime_data = anime_data_raw[columns_to_keep].copy()

    anime_data = anime_data.dropna(subset=['Members', 'Completed', 'Watching'])
    anime_data = anime_data[
        (anime_data['Members'] > 0) &
        (anime_data['Completed'] > 0) &
        (anime_data['Watching'] > 0)
        ].reset_index(drop=True)
    print(homework(anime_data,'Completed',5))