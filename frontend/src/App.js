import React, { useState, useEffect, useRef } from 'react';
import { HotTable } from '@handsontable/react';
import { registerAllModules } from 'handsontable/registry';
import 'handsontable/dist/handsontable.full.min.css';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';
import { Line } from 'react-chartjs-2';
import axios from 'axios';
import './App.css';

// Register Handsontable modules
registerAllModules();

// Register ChartJS components
ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend
);

const API_BASE_URL = 'http://localhost:5000/api';

function App() {
  const [selectedDate, setSelectedDate] = useState('');
  const [availableDates, setAvailableDates] = useState([]);
  const [tableData, setTableData] = useState([]);
  const [bootstrapResult, setBootstrapResult] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);
  const hotTableRef = useRef(null);

  // 초기 로드: 사용 가능한 날짜 목록 가져오기
  useEffect(() => {
    fetchAvailableDates();
  }, []);

  const fetchAvailableDates = async () => {
    try {
      const response = await axios.get(`${API_BASE_URL}/dates`);
      setAvailableDates(response.data);
      if (response.data.length > 0) {
        setSelectedDate(response.data[0]);
      }
    } catch (err) {
      setError('날짜 목록을 불러오는데 실패했습니다.');
      console.error(err);
    }
  };

  // 날짜 선택 시 해당 날짜의 데이터 로드
  useEffect(() => {
    if (selectedDate) {
      fetchRatesForDate(selectedDate);
    }
  }, [selectedDate]);

  const fetchRatesForDate = async (date) => {
    try {
      setIsLoading(true);
      const response = await axios.get(`${API_BASE_URL}/rates/${date}`);
      const formattedData = response.data.map(item => [item.tenor, item.rate]);
      setTableData(formattedData);
      setBootstrapResult(null); // 새 데이터 로드 시 이전 결과 초기화
      setError(null);
    } catch (err) {
      setError('금리 데이터를 불러오는데 실패했습니다.');
      console.error(err);
    } finally {
      setIsLoading(false);
    }
  };

  const handleBootstrap = async () => {
    try {
      setIsLoading(true);
      setError(null);

      // 스프레드시트 데이터 가져오기
      const hotInstance = hotTableRef.current.hotInstance;
      const data = hotInstance.getData();

      // 빈 행 필터링 및 데이터 변환
      const ratesData = data
        .filter(row => row[0] && row[1])
        .map(row => ({
          tenor: row[0],
          rate: parseFloat(row[1])
        }));

      if (ratesData.length === 0) {
        setError('유효한 금리 데이터가 없습니다.');
        setIsLoading(false);
        return;
      }

      // Bootstrap API 호출
      const response = await axios.post(`${API_BASE_URL}/bootstrap`, {
        valueDate: selectedDate,
        rates: ratesData
      });

      setBootstrapResult(response.data);
    } catch (err) {
      setError('부트스트래핑 계산에 실패했습니다: ' + (err.response?.data?.error || err.message));
      console.error(err);
    } finally {
      setIsLoading(false);
    }
  };

  const handleAddRow = () => {
    const hotInstance = hotTableRef.current.hotInstance;
    const rowCount = hotInstance.countRows();
    hotInstance.alter('insert_row_below', rowCount);
  };

  const handleClearData = () => {
    setTableData([]);
    setBootstrapResult(null);
  };

  // 차트 데이터 준비
  const chartData = bootstrapResult ? {
    labels: bootstrapResult.zeroRates.map(r => r.tenor),
    datasets: [
      {
        label: 'Zero Rate (%)',
        data: bootstrapResult.zeroRates.map(r => r.rate),
        borderColor: 'rgb(75, 192, 192)',
        backgroundColor: 'rgba(75, 192, 192, 0.2)',
        tension: 0.4,
      },
      {
        label: 'Forward Rate (%)',
        data: bootstrapResult.forwardRates.map(r => r.rate),
        borderColor: 'rgb(255, 99, 132)',
        backgroundColor: 'rgba(255, 99, 132, 0.2)',
        tension: 0.4,
      }
    ]
  } : null;

  const chartOptions = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        position: 'top',
      },
      title: {
        display: true,
        text: 'Zero Rate & Instantaneous Forward Rate',
        font: {
          size: 18
        }
      },
    },
    scales: {
      y: {
        title: {
          display: true,
          text: 'Rate (%)'
        }
      },
      x: {
        title: {
          display: true,
          text: 'Tenor'
        }
      }
    }
  };

  return (
    <div className="App">
      <header className="header">
        <h1>🏦 KRW IRS Bootstrapping Dashboard</h1>
        <p>Interest Rate Swap 금리 부트스트래핑 계산기</p>
      </header>

      <div className="container">
        {/* 컨트롤 패널 */}
        <div className="control-panel">
          <div className="control-group">
            <label htmlFor="date-select">기준일 선택:</label>
            <select
              id="date-select"
              value={selectedDate}
              onChange={(e) => setSelectedDate(e.target.value)}
              className="date-select"
            >
              {availableDates.map(date => (
                <option key={date} value={date}>{date}</option>
              ))}
            </select>
          </div>

          <div className="button-group">
            <button onClick={handleBootstrap} disabled={isLoading} className="btn btn-primary">
              {isLoading ? '계산 중...' : '🚀 Bootstrap'}
            </button>
            <button onClick={handleAddRow} className="btn btn-secondary">
              ➕ 행 추가
            </button>
            <button onClick={handleClearData} className="btn btn-secondary">
              🗑️ 데이터 초기화
            </button>
          </div>
        </div>

        {error && (
          <div className="error-message">
            ⚠️ {error}
          </div>
        )}

        {/* 스프레드시트 */}
        <div className="spreadsheet-container">
          <h2>📊 IRS 금리 데이터</h2>
          <p className="hint">💡 엑셀에서 데이터를 복사하여 붙여넣을 수 있습니다</p>
          
          <HotTable
            ref={hotTableRef}
            data={tableData}
            colHeaders={['Tenor', 'Rate (%)']}
            rowHeaders={true}
            width="100%"
            height="400"
            licenseKey="non-commercial-and-evaluation"
            columns={[
              { data: 0, type: 'text' },
              { data: 1, type: 'numeric', numericFormat: { pattern: '0.0000' } }
            ]}
            contextMenu={true}
            manualColumnResize={true}
            manualRowResize={true}
            autoWrapRow={true}
            autoWrapCol={true}
            stretchH="all"
            className="handsontable"
          />
        </div>

        {/* 차트 */}
        {bootstrapResult && (
          <div className="chart-container">
            <h2>📈 부트스트래핑 결과</h2>
            <div className="chart-wrapper">
              <Line data={chartData} options={chartOptions} />
            </div>

            {/* 결과 테이블 */}
            <div className="results-grid">
              <div className="result-table">
                <h3>Zero Rates</h3>
                <table>
                  <thead>
                    <tr>
                      <th>Tenor</th>
                      <th>Rate (%)</th>
                    </tr>
                  </thead>
                  <tbody>
                    {bootstrapResult.zeroRates.map((item, idx) => (
                      <tr key={idx}>
                        <td>{item.tenor}</td>
                        <td>{item.rate.toFixed(4)}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>

              <div className="result-table">
                <h3>Forward Rates</h3>
                <table>
                  <thead>
                    <tr>
                      <th>Tenor</th>
                      <th>Rate (%)</th>
                    </tr>
                  </thead>
                  <tbody>
                    {bootstrapResult.forwardRates.map((item, idx) => (
                      <tr key={idx}>
                        <td>{item.tenor}</td>
                        <td>{item.rate.toFixed(4)}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          </div>
        )}
      </div>

      <footer className="footer">
        <p>Powered by QuantLib & React</p>
      </footer>
    </div>
  );
}

export default App;

