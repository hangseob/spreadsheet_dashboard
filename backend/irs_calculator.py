import QuantLib as ql
from datetime import datetime
import numpy as np
import logging

# 로깅 설정
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

class IRSBootstrapper:
    """QuantLib을 이용한 KRW IRS Bootstrapping"""
    
    def __init__(self):
        self.calendar = ql.SouthKorea()
        self.day_count = ql.Actual365Fixed()
        self.business_convention = ql.ModifiedFollowing
        logger.info("IRSBootstrapper initialized")
        
    def parse_tenor(self, tenor_str):
        """Tenor 문자열을 QuantLib Period로 변환"""
        if tenor_str.endswith('M'):
            months = int(tenor_str[:-1])
            return ql.Period(months, ql.Months)
        elif tenor_str.endswith('Y'):
            years = int(tenor_str[:-1])
            return ql.Period(years, ql.Years)
        else:
            raise ValueError(f"Invalid tenor format: {tenor_str}")
    
    def tenor_to_years(self, tenor_str):
        """Tenor를 연수로 변환"""
        if tenor_str.endswith('M'):
            return int(tenor_str[:-1]) / 12.0
        elif tenor_str.endswith('Y'):
            return float(tenor_str[:-1])
        return 0
    
    def bootstrap(self, value_date_str, rates_data):
        """
        IRS 부트스트래핑 수행
        
        Args:
            value_date_str: 기준일 (YYYY-MM-DD)
            rates_data: [{tenor: '3M', rate: 3.5}, ...] 형식의 금리 데이터
        
        Returns:
            {
                'zeroRates': [{tenor, years, rate}, ...],
                'forwardRates': [{tenor, years, rate}, ...],
                'discountFactors': [{tenor, years, df}, ...]
            }
        """
        
        logger.info(f"=" * 80)
        logger.info(f"Starting Bootstrap Process")
        logger.info(f"Value Date: {value_date_str}")
        logger.info(f"Number of input rates: {len(rates_data)}")
        logger.info(f"Input rates: {rates_data}")
        
        # 기준일 설정
        date_parts = value_date_str.split('-')
        value_date = ql.Date(int(date_parts[2]), int(date_parts[1]), int(date_parts[0]))
        ql.Settings.instance().evaluationDate = value_date
        logger.debug(f"QuantLib evaluation date set to: {value_date}")
        
        # 헬퍼 생성
        helpers = []
        
        logger.info(f"\n{'='*80}")
        logger.info("Creating Swap Rate Helpers")
        logger.info(f"{'='*80}")
        
        for idx, rate_entry in enumerate(rates_data):
            tenor_str = rate_entry['tenor']
            rate = rate_entry['rate'] / 100.0  # 퍼센트를 소수로 변환
            
            period = self.parse_tenor(tenor_str)
            
            logger.debug(f"\nHelper #{idx+1}:")
            logger.debug(f"  Tenor: {tenor_str}")
            logger.debug(f"  Rate: {rate_entry['rate']}% ({rate})")
            logger.debug(f"  Period: {period}")
            
            # IRS 헬퍼 생성
            helper = ql.SwapRateHelper(
                ql.QuoteHandle(ql.SimpleQuote(rate)),
                period,
                self.calendar,
                ql.Quarterly,  # 고정금리 지급 빈도
                self.business_convention,
                self.day_count,
                ql.Euribor3M()  # 변동금리 지수 (KRW CD 대용)
            )
            helpers.append(helper)
            logger.debug(f"  Helper created successfully")
        
        logger.info(f"\nTotal helpers created: {len(helpers)}")
        
        # Yield Curve 구성
        logger.info(f"\n{'='*80}")
        logger.info("Building Yield Curve")
        logger.info(f"{'='*80}")
        logger.info("Method: PiecewiseLogCubicDiscount")
        logger.info(f"Day Count: {self.day_count}")
        
        curve = ql.PiecewiseLogCubicDiscount(value_date, helpers, self.day_count)
        curve.enableExtrapolation()
        logger.info("Yield curve constructed successfully")
        
        # 결과 추출
        logger.info(f"\n{'='*80}")
        logger.info("Extracting Results from Curve")
        logger.info(f"{'='*80}")
        
        zero_rates = []
        forward_rates = []
        discount_factors = []
        
        # 더 세밀한 기간 포인트 생성
        tenors_to_calculate = self._generate_calculation_points(rates_data)
        logger.info(f"Calculation points: {tenors_to_calculate}")
        
        for tenor_str in tenors_to_calculate:
            years = self.tenor_to_years(tenor_str)
            target_date = self.calendar.advance(value_date, self.parse_tenor(tenor_str))
            
            logger.debug(f"\nCalculating for tenor {tenor_str} ({years:.2f} years):")
            logger.debug(f"  Target date: {target_date}")
            
            # Zero Rate
            zero_rate = curve.zeroRate(
                target_date,
                self.day_count,
                ql.Continuous
            ).rate()
            
            logger.debug(f"  Zero Rate: {zero_rate * 100:.4f}%")
            
            zero_rates.append({
                'tenor': tenor_str,
                'years': years,
                'rate': round(zero_rate * 100, 4)
            })
            
            # Discount Factor
            df = curve.discount(target_date)
            logger.debug(f"  Discount Factor: {df:.6f}")
            
            discount_factors.append({
                'tenor': tenor_str,
                'years': years,
                'df': round(df, 6)
            })
            
            # Forward Rate (1M forward)
            if years >= 1/12:
                forward_date = self.calendar.advance(value_date, ql.Period(1, ql.Months))
                forward_rate = curve.forwardRate(
                    target_date,
                    self.calendar.advance(target_date, ql.Period(1, ql.Months)),
                    self.day_count,
                    ql.Simple
                ).rate()
                
                logger.debug(f"  Forward Rate: {forward_rate * 100:.4f}%")
                
                forward_rates.append({
                    'tenor': tenor_str,
                    'years': years,
                    'rate': round(forward_rate * 100, 4)
                })
        
        logger.info(f"\n{'='*80}")
        logger.info("Bootstrap Completed Successfully")
        logger.info(f"{'='*80}")
        logger.info(f"Zero Rates calculated: {len(zero_rates)}")
        logger.info(f"Forward Rates calculated: {len(forward_rates)}")
        logger.info(f"Discount Factors calculated: {len(discount_factors)}")
        
        return {
            'zeroRates': zero_rates,
            'forwardRates': forward_rates,
            'discountFactors': discount_factors
        }
    
    def _generate_calculation_points(self, rates_data):
        """계산할 포인트 생성 (입력 tenor + 중간 포인트)"""
        tenors = []
        
        # 입력 데이터의 tenor 추가
        input_tenors = [r['tenor'] for r in rates_data]
        tenors.extend(input_tenors)
        
        # 차트를 위한 추가 포인트
        max_years = max([self.tenor_to_years(t) for t in input_tenors])
        
        # 중간 포인트 추가
        if max_years >= 1:
            for year in range(1, int(max_years) + 1):
                tenor = f"{year}Y"
                if tenor not in tenors:
                    tenors.append(tenor)
        
        # Tenor를 기간순으로 정렬
        tenors.sort(key=lambda t: self.tenor_to_years(t))
        
        return tenors

