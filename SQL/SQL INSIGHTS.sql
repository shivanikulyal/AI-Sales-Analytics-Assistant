-- create database sales_analytics;

use sales_analytics;

SELECT COUNT(*)
FROM sales;

select * from sales;
select count(*) as toatal_rows from sales;

select sum(sales) as total_sales  from sales;

#Total KPI's

select ROUND(SUM(Sales) / COUNT(DISTINCT Order_ID), 2) AS Average_Order_Value
from sales;
SELECT ROUND(SUM(Sales), 2) AS Total_Sales from sales;
SELECT ROUND(SUM(Profit),2) as Total_Profit from sales;
select count(distinct Order_ID) as Total_Orders from sales;
select count(distinct Customer_ID) as Total_Customers from sales;

-- sales by region
select Region,ROUND(SUM(Sales),2) as Total_Sales
from sales group by Region order by Region desc;

-- Profit by region
select Region,ROUND(SUM(Profit),2) as Total_Profit
from sales group by Region order by Region desc;

-- sales by segment
select Segment,ROUND(SUM(Sales),2) as Total_Sales
from sales group by Segment order by Segment;

-- profit by segment
select Segment,ROUND(SUM(Profit),2) as Total_Profit
from sales group by Segment order by Segment;

select Product_Name,sum(Profit) as total_profit 
from sales group by Product_Name order by total_profit desc limit 10;

-- loss making product
-- select Product_Name,sum(Profit) as total_profit 
-- from sales group by Product_Name order by total_profit asc limit 10; or

SELECT Product_Name,ROUND(SUM(Profit), 2) AS Total_Profit
FROM sales
GROUP BY Product_Name
HAVING Total_Profit < 0
ORDER BY Total_Profit;




-- sales by month
SELECT Month,ROUND(SUM(Sales), 2) AS Total_Sales
FROM sales
GROUP BY Month
ORDER BY Total_Sales DESC;


SELECT Customer_Name,ROUND(SUM(Sales), 2) AS Total_Sales
FROM sales
GROUP BY Customer_Name
ORDER BY Total_Sales DESC
limit 5;


SELECT Category,ROUND(SUM(Sales), 2) AS Total_Sales,
ROUND(SUM(Profit), 2) AS Total_Profit
FROM sales
GROUP BY Category
ORDER BY Total_Profit DESC;


-- Rank product by profit
SELECT Product_Name,ROUND(SUM(Profit), 2) AS Total_Profit,
RANK() OVER(ORDER BY SUM(Profit) DESC) AS Profit_Rank
FROM sales
GROUP BY Product_Name;

-- Rank product by sales
SELECT Product_Name,ROUND(SUM(Sales), 2) AS Total_Sales,
RANK() OVER(
        ORDER BY SUM(Sales) DESC
    ) AS Sales_Rank
FROM sales
GROUP BY Product_Name;

-- DENSE RANK BY SALES
select Product_Name,round(SUM(Sales),2),
dense_rank() Over(order by sum(Sales) Desc) as sales_Rank
from sales group by Product_Name;

-- TOP PRODUCTS WITHIN EACH CATEGORY 
Select * from(select Product_Name,Category,round(SUM(Sales),2) as Total_Sales,
dense_rank() Over(partition by Category order by sum(Sales) Desc) as Category_Rank
from sales group by Product_Name,Category)ranked_products where Category_Rank<=3;





-- Running total
SELECT Month,ROUND(SUM(Sales), 2) AS Monthly_Sales,
ROUND(SUM(SUM(Sales)) OVER(ORDER BY SUM(Sales)),2) AS Running_Total
FROM sales
GROUP BY Month;


SELECT
    Month,
    ROUND(SUM(Sales), 2) AS Monthly_Sales,
    ROUND(
        SUM(SUM(Sales)) OVER (
            ORDER BY FIELD(Month,
                'January','February','March','April','May','June',
                'July','August','September','October','November','December'
            )
        ), 2
    ) AS Running_Total
FROM sales
GROUP BY Month
ORDER BY FIELD(Month,
    'January','February','March','April','May','June',
    'July','August','September','October','November','December'
);


WITH region_sales AS (SELECT Region,ROUND(SUM(Sales), 2) AS Total_Sales 
FROM sales
GROUP BY Region
)
SELECT *
FROM region_sales
WHERE Total_Sales > 500000;
