FROM mambaorg/micromamba:1.5.8

WORKDIR /work
COPY . /work

RUN micromamba create -y -n longread-qc -f environment.yml &&     micromamba clean --all --yes

ENV PATH=/opt/conda/envs/longread-qc/bin:$PATH
SHELL ["/bin/bash", "-lc"]

CMD ["bash", "-lc", "snakemake --use-conda --cores 2"]
