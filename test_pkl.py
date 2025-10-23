import pickle

with open('pkl/template_data/inference_infos.pkl', 'rb') as f:
    data = pickle.load(f)

data['infos'] = [data['infos'][0]]
print(data)
# print(type(data))
# print(type(data['infos'][0]))

