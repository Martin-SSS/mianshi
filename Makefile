PYTHON ?= python

.PHONY: run package

run:
	$(PYTHON) -m src.run_simulations

package:
	tar -cvf firstname.lastname.tar \
		src \
		output \
		README.md \
		REPORT.md \
		requirements.txt \
		job_list.zip \
		job_list_3-1.zip \
		Makefile
