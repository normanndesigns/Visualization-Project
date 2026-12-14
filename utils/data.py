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



# def market_share():
#     Market_share_data_airbus = airbus_data
#     Market_share_data_airbus['Manufacturer'] = 'Airbus'

#     Market_share_data_boeing = boeing_data
#     Market_share_data_boeing['Manufacturer'] = 'Boeing'

#     market_share_quarterly = pd.concat(
#         [Market_share_data_airbus, Market_share_data_boeing],
#         ignore_index=True
#     )
    
#     market_share_quarterly['Period'] = (
#         pd.to_datetime(market_share_quarterly['Date'])
#         .dt.to_period('Q')
#         .astype(str)
#         .str.replace('Q', ' Q')
#     )

#     gross_orders_quarterly_grouped = market_share_quarterly.groupby(
#         ['Period', 'Manufacturer']
#     )['Gross orders'].sum().reset_index()

#     gross_orders_quarterly = gross_orders_quarterly_grouped.pivot(
#         index='Period',
#         columns='Manufacturer',
#         values='Gross orders'
#     ).fillna(0)

#     gross_orders_quarterly['Airbus Percentage'] = np.where(
#         (gross_orders_quarterly['Airbus'] + gross_orders_quarterly['Boeing']) == 0,
#         50,
#         (gross_orders_quarterly['Airbus'] /
#         (gross_orders_quarterly['Airbus'] + gross_orders_quarterly['Boeing'])) * 100
#     )

#     gross_orders_quarterly['Boeing Percentage'] = (
#         100 - gross_orders_quarterly['Airbus Percentage']
#     )

#     gross_orders_quarterly = gross_orders_quarterly.reset_index()

#     return gross_orders_quarterly

def market_share():
    Market_share_data_airbus = airbus_data.copy()
    Market_share_data_airbus['Manufacturer'] = 'Airbus'

    Market_share_data_boeing = boeing_data.copy()
    Market_share_data_boeing['Manufacturer'] = 'Boeing'

    market_share_half_yearly = pd.concat(
        [Market_share_data_airbus, Market_share_data_boeing],
        ignore_index=True
    )

    dates = pd.to_datetime(market_share_half_yearly['Date'])

    market_share_half_yearly['Period'] = (
        dates.dt.year.astype(str) +
        ' H' +
        np.where(dates.dt.month <= 6, '1', '2')
    )

    gross_orders_half_yearly_grouped = market_share_half_yearly.groupby(
        ['Period', 'Manufacturer']
    )['Total net orders'].sum().reset_index()

    gross_orders_half_yearly = gross_orders_half_yearly_grouped.pivot(
        index='Period',
        columns='Manufacturer',
        values='Total net orders'
    ).fillna(0)

    total_orders = (
        gross_orders_half_yearly['Airbus'] +
        gross_orders_half_yearly['Boeing']
    )

    valid = (
        (gross_orders_half_yearly['Airbus'] >= 0) &
        (gross_orders_half_yearly['Boeing'] >= 0) &
        (total_orders > 0)
    )

    gross_orders_half_yearly['Airbus Percentage'] = np.where(
        valid,
        gross_orders_half_yearly['Airbus'] / total_orders * 100,
        np.nan
    )

    gross_orders_half_yearly['Boeing Percentage'] = (
        100 - gross_orders_half_yearly['Airbus Percentage']
    )

    return gross_orders_half_yearly.reset_index()

net_orders = net_order()
market_shares = market_share()

