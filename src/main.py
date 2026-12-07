import pandapower as pp
import pandapower.networks as pn
from reports.excel_exporters import ( export_input )

net: pp.pandapowerNet = pn.case300()

export_input("C:\\devgit\\pandapower\\data\\case300_input.xlsx", net)

# pp.runpp(net)

# print(net.res_bus)