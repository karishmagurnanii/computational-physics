"""Run from this directory. Download public inputs once, then verify checksums."""
import hashlib
import zipfile
from pathlib import Path
from urllib.request import urlretrieve

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import least_squares

def dataset(name, url, digest):
    path = Path(name)
    if not path.exists():
        urlretrieve(url, path)
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"Check upstream data version for {name}")
    return path

def chart(name, xlabel, ylabel):
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.legend(frameon=False)
    plt.tight_layout()
    plt.savefig(name + ".png", dpi=160)
    plt.close()

def rotation():
    path = dataset("sparc.zip", "https://zenodo.org/records/16284118/files/Rotmod_LTG.zip", "0a80cc90714828cc28b7dd57923576714d209f2490328c087c4a4ad607faf588")
    with zipfile.ZipFile(path) as archive:
        r, v, err, gas, disk, bulge = np.loadtxt(archive.open("NGC2403_rotmod.dat"), unpack=True)[:6]
    baryon = gas*abs(gas) + .5*disk*abs(disk) + .7*bulge*abs(bulge)
    plt.errorbar(r, v, err, fmt=".", color="#243944", label="NGC 2403")
    for model in ("NFW", "Pseudo-isothermal"):
        def prediction(params):
            scale, speed = params
            x = r / scale
            shape = (np.log1p(x)-x/(1+x))/x if model=="NFW" else 1-np.arctan(x)/x
            return np.sqrt(baryon + speed**2 * shape)
        fit = least_squares(lambda p: (prediction(p)-v)/err, [5,200], bounds=([.01,1],[500,2000]))
        assert fit.success and not fit.active_mask.any()
        reduced = 2*fit.cost/(len(r)-2)
        print(model, len(r), fit.x, reduced)
        plt.plot(r, prediction(fit.x), label=f"{model}  χ²/ν = {reduced:.2f}")
    chart("rotation", "Radius (kpc)", "Circular speed (km/s)")

def supernovae():
    path = dataset("sn.txt", "https://raw.githubusercontent.com/dscolnic/Pantheon/master/lcparam_full_long.txt", "9d0e3d2d2b3b460fd2d1a474f2b69a4c22c67d3e15bb2f0efdefed1607ba29a1")
    z, zh, mag, sigma = np.loadtxt(path, usecols=(1,2,4,5), unpack=True)
    grid = np.linspace(0,z.max(),4097)
    weights = sigma**-2
    def loglike(omega):
        if not .01 <= omega <= .99:
            return -np.inf
        distance = cumulative_trapezoid((1+omega*((1+grid)**3-1))**-.5, grid, initial=0)
        offset = mag - 5*np.log10((1+zh)*np.interp(z,grid,distance))
        residual = offset - np.average(offset,weights=weights)
        return -.5*np.sum(weights*residual**2)
    rng = np.random.default_rng(19)
    state = .4
    score = loglike(state)
    chain = []
    for _ in range(15000):
        candidate = rng.normal(state,.05)
        new = loglike(candidate)
        if np.log(rng.random()) < new-score:
            state, score = candidate, new
        chain.append(state)
    samples = chain[1000:]
    x = np.linspace(.01,.99,981)
    logp = np.array([loglike(t) for t in x])
    p = np.exp(logp-logp.max())
    assert abs(np.mean(samples)-np.average(x,weights=p)) < .003
    print(len(z), np.percentile(samples,[16,50,84]))
    plt.hist(samples, bins=38, density=True, alpha=.55, label="Metropolis samples")
    plt.plot(x,p/(p.sum()*.001),label="Grid check")
    plt.xlim(.15,.45)
    chart("posterior","Matter density parameter Ωₘ", "Posterior density")

def signal():
    rng = np.random.default_rng(21)
    n = 64
    cube = rng.normal(size=(n,n,n))
    foreground = 100*rng.normal(size=(n,n,1))*np.linspace(1,.8,n)
    design = np.column_stack([np.ones(n),np.linspace(-1,1,n)])
    clean = np.eye(n)-design@np.linalg.pinv(design)
    assert np.max(abs(foreground@clean)) < 1e-9
    def power(data):
        return np.mean(abs(np.fft.rfft(data,axis=-1,norm="ortho"))**2,axis=(0,1))
    target = cube@clean
    plt.plot(power(target)[1:],label="Filtered signal")
    for hours in [1,10,100]:
        noise = rng.normal(size=cube.shape)*5/np.sqrt(hours)
        measured = (cube+foreground+noise)@clean
        snr = target.std()/(measured-target).std()
        assert np.isclose(snr,np.sqrt(hours)/5,rtol=.02)
        print(hours,snr)
        plt.plot(power(measured)[1:],label=f"{hours} h")
    plt.yscale("log")
    chart("signal","Fourier mode along frequency axis","Mean power (arbitrary units)")

if __name__ == "__main__":
    rotation()
    supernovae()
    signal()
