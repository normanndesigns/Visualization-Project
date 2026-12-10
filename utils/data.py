import pandas as pd
import numpy as np

airbus_data: pd.DataFrame = pd.read_csv('./dataset/airbus_gross_orders.csv')
boeing_data: pd.DataFrame = pd.read_csv('./dataset/boeing_gross_orders.csv')

def prepare_netorder_data(data, manufacture):
    Data_net_orders = data
    Data_net_orders['Date'] = pd.to_datetime(
        Data_net_orders['Month'],
        format='%b %Y'
    )

    Data_net_orders = Data_net_orders[
        ['Date', 'Total net orders', 'Cancellations']
    ]
    Data_net_orders['Manufacturer'] = manufacture

    return Data_net_orders

def net_order():
    Airbus_net_orders = prepare_netorder_data(airbus_data, 'Airbus')
    Boeing_net_orders = prepare_netorder_data(boeing_data, 'Boeing')

    net_orders = pd.concat(
        [Airbus_net_orders, Boeing_net_orders],
        ignore_index=True
    )

    net_orders = net_orders.loc[
        (net_orders['Date'] >= '2015-01-01') &
        (net_orders['Date'] < '2025-01-01')
    ].copy()

    net_orders = net_orders.sort_values(
        ['Manufacturer', 'Date']
    )

    return net_orders



def market_share():
    Market_share_data_airbus = airbus_data
    Market_share_data_airbus['Manufacturer'] = 'Airbus'

    Market_share_data_boeing = boeing_data
    Market_share_data_boeing['Manufacturer'] = 'Boeing'

    market_share_half_yearly = pd.concat(
        [Market_share_data_airbus, Market_share_data_boeing],
        ignore_index=True
    )
    market_share_half_yearly['Period'] = pd.to_datetime(
        market_share_half_yearly['Date']
    ).dt.to_period('2Q').astype(str)

    gross_orders_half_yearly_grouped = market_share_half_yearly.groupby(
        ['Period', 'Manufacturer']
    )['Gross orders'].sum().reset_index()

    gross_orders_half_yearly = gross_orders_half_yearly_grouped.pivot(
        index='Period',
        columns='Manufacturer',
        values='Gross orders'
    ).fillna(0)

    gross_orders_half_yearly['Airbus Percentage'] = np.where(
        (gross_orders_half_yearly['Airbus'] + gross_orders_half_yearly['Boeing']) == 0,
        50,
        (gross_orders_half_yearly['Airbus'] /
        (gross_orders_half_yearly['Airbus'] + gross_orders_half_yearly['Boeing'])) * 100
    )

    gross_orders_half_yearly['Boeing Percentage'] = (
        100 - gross_orders_half_yearly['Airbus Percentage']
    )

    gross_orders_half_yearly = gross_orders_half_yearly.reset_index()

    return gross_orders_half_yearly



net_orders = net_order()
market_shares = market_share()

