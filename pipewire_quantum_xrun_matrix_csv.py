def main():
 import os,json
 print(json.dumps(dict(tool='PipeWire_Quantum_XRUN_Matrix_CSV',load=os.getloadavg())))
if __name__=="__main__": main()
