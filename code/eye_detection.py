import pickle, json, numpy as np, tensorflow as tf from tensorflow import keras
from tensorflow.keras import layers
def load(name):
d = pickle.load(open(f'dataset/{name}_eyes.pickle', 'rb')) return d['train_dataset'], d['train_labels'], d['test_dataset'],
d['test_labels']
def norm(x):
mn = x.min(axis=(1, 2, 3), keepdims=True)
mx = x.max(axis=(1, 2, 3), keepdims=True) return (x - mn) / (mx - mn + 1e-6)

a, b, c, d = load('open')
e, f, g, h = load('closed')
xtr = norm(np.concatenate([a, e])).astype('float32') ytr = np.concatenate([b, f]).astype('float32')
xte = norm(np.concatenate([c, g])).astype('float32') yte = np.concatenate([d, h]).astype('float32')
rng = np.random.default_rng(1)
idx = rng.permutation(len(xtr)); xtr, ytr = xtr[idx], ytr[idx] nval = int(0.1 * len(xtr))
xva, yva, xtr, ytr = xtr[:nval], ytr[:nval], xtr[nval:], ytr[nval:]

tf.random.set_seed(1)
aug = keras.Sequential([layers.RandomFlip('horizontal'), layers.RandomTranslation(0.08, 0.08), layers.RandomContrast(0.2)]) model = keras.Sequential([
keras.Input((24, 24, 1)), aug,
layers.Conv2D(6, 3, activation='relu', name='conv1'), layers.MaxPooling2D(2),
layers.Conv2D(12, 3, activation='relu', name='conv2'), layers.MaxPooling2D(2),
layers.Flatten(), layers.Dropout(0.3),
layers.Dense(16, activation='relu', name='fc1'), layers.Dense(1, activation='sigmoid', name='out'),
])
model.compile(keras.optimizers.Adam(2e-3), 'binary_crossentropy', metrics=['accuracy'])
hist = model.fit(xtr, ytr, validation_data=(xva, yva), epochs=100, batch_size=64, verbose=0,
callbacks=[keras.callbacks.EarlyStopping(patience=12,
 

p = model.predict(xte, verbose=0).ravel()
pred = (p >= 0.5).astype(int); y = yte.ravel().astype(int)
tp = int(((pred == 1) & (y == 1)).sum()); tn = int(((pred == 0) & (y == 0)).sum())
fp = int(((pred == 1) & (y == 0)).sum()); fn = int(((pred == 0) & (y == 1)).sum()) acc = (tp + tn) / len(y)
prec_closed = tn / (tn + fn); rec_closed = tn / (tn + fp)
res = dict(n_train=len(xtr), n_val=len(xva), n_test=len(xte), epochs=len(hist.history['loss']),
acc=acc, tp_open=tp, tn_closed=tn, fp=fp, fn=fn, prec_closed=prec_closed, rec_closed=rec_closed,
params=int(model.count_params()), history={k: [float(v) for v in vals] for k, vals in hist.history.items()})
json.dump(res, open('metrics.json', 'w'), indent=1) np.save('xte.npy', xte[:40]); np.save('pte.npy', p[:40]) model.save('eye_cnn.keras')

def arr(name, a):
flat = ', '.join(f'{v:.7g}f' for v in a.ravel())
return f'static const float {name}[{a.size}] = {{{flat}}};\n'
W = {l.name: l.get_weights() for l in model.layers if l.get_weights()}
out = '#ifndef EYE_CNN_WEIGHTS_H\n#define EYE_CNN_WEIGHTS_H\n' out += arr('C1_W', W['conv1'][0].transpose(3, 0, 1, 2)) + arr('C1_B', W['conv1'][1])
out += arr('C2_W', W['conv2'][0].transpose(3, 0, 1, 2)) + arr('C2_B', W['conv2'][1])
out += arr('F1_W', W['fc1'][0].T) + arr('F1_B', W['fc1'][1])
out += arr('F2_W', W['out'][0].T) + arr('F2_B', W['out'][1]) out += '#endif\n'
open('eye_cnn_weights.h', 'w').write(out)
print(json.dumps({k: v for k, v in res.items() if k != 'history'}, indent=1))
