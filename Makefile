.PHONY: build push deploy verify test-self-healing

build push deploy verify test-self-healing:
	bash mlops/deploy.sh $@
