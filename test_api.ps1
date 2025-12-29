# KRW IRS Dashboard API Test Script
# PowerShell script to test all API endpoints

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "KRW IRS Dashboard - API Test Suite" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

$baseUrl = "http://localhost:5000"
$testsPassed = 0
$testsFailed = 0

function Test-Endpoint {
    param(
        [string]$Name,
        [string]$Url,
        [string]$Method = "GET",
        [object]$Body = $null
    )
    
    Write-Host "Testing: $Name" -ForegroundColor Yellow
    
    try {
        if ($Method -eq "GET") {
            $response = Invoke-RestMethod -Uri $Url -Method Get -ErrorAction Stop
        } else {
            $jsonBody = $Body | ConvertTo-Json -Depth 10
            $response = Invoke-RestMethod -Uri $Url -Method Post -Body $jsonBody -ContentType "application/json" -ErrorAction Stop
        }
        
        Write-Host "  [PASS] $Name" -ForegroundColor Green
        $script:testsPassed++
        return $response
    }
    catch {
        Write-Host "  [FAIL] $Name" -ForegroundColor Red
        Write-Host "  Error: $($_.Exception.Message)" -ForegroundColor Red
        $script:testsFailed++
        return $null
    }
}

Write-Host "1. Health Check" -ForegroundColor Cyan
Write-Host "----------------------------------------"
$health = Test-Endpoint -Name "Server Health" -Url "$baseUrl/health"
if ($health) {
    Write-Host "  Status: $($health.status)" -ForegroundColor Gray
}
Write-Host ""

Write-Host "2. Get Available Dates" -ForegroundColor Cyan
Write-Host "----------------------------------------"
$dates = Test-Endpoint -Name "Available Dates" -Url "$baseUrl/api/dates"
if ($dates) {
    Write-Host "  Total dates: $($dates.Count)" -ForegroundColor Gray
    Write-Host "  First date: $($dates[0])" -ForegroundColor Gray
    Write-Host "  Last date: $($dates[-1])" -ForegroundColor Gray
}
Write-Host ""

Write-Host "3. Get Rates for Specific Date" -ForegroundColor Cyan
Write-Host "----------------------------------------"
if ($dates -and $dates.Count -gt 0) {
    $testDate = $dates[0]
    $rates = Test-Endpoint -Name "Rates for $testDate" -Url "$baseUrl/api/rates/$testDate"
    if ($rates) {
        Write-Host "  Total rates: $($rates.Count)" -ForegroundColor Gray
        Write-Host "  Sample rates:" -ForegroundColor Gray
        $rates | Select-Object -First 3 | ForEach-Object {
            Write-Host "    $($_.tenor): $($_.rate)%" -ForegroundColor Gray
        }
    }
}
Write-Host ""

Write-Host "4. Bootstrap Calculation" -ForegroundColor Cyan
Write-Host "----------------------------------------"
$bootstrapBody = @{
    valueDate = "2025-11-03"
    rates = @(
        @{ tenor = "3M"; rate = 3.20 },
        @{ tenor = "6M"; rate = 3.25 },
        @{ tenor = "1Y"; rate = 3.35 },
        @{ tenor = "2Y"; rate = 3.50 },
        @{ tenor = "3Y"; rate = 3.60 },
        @{ tenor = "5Y"; rate = 3.70 },
        @{ tenor = "10Y"; rate = 3.80 }
    )
}

$bootstrapResult = Test-Endpoint -Name "Bootstrap Calculation" -Url "$baseUrl/api/bootstrap" -Method "POST" -Body $bootstrapBody
if ($bootstrapResult) {
    Write-Host "  Zero Rates calculated: $($bootstrapResult.zeroRates.Count)" -ForegroundColor Gray
    Write-Host "  Forward Rates calculated: $($bootstrapResult.forwardRates.Count)" -ForegroundColor Gray
    Write-Host "  Sample Zero Rate (1Y): $($bootstrapResult.zeroRates | Where-Object {$_.tenor -eq '1Y'} | Select-Object -ExpandProperty rate)%" -ForegroundColor Gray
}
Write-Host ""

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Test Results" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Tests Passed: $testsPassed" -ForegroundColor Green
Write-Host "Tests Failed: $testsFailed" -ForegroundColor $(if ($testsFailed -eq 0) { "Green" } else { "Red" })
Write-Host ""

if ($testsFailed -eq 0) {
    Write-Host "All tests passed! ✓" -ForegroundColor Green
} else {
    Write-Host "Some tests failed. Please check the backend server." -ForegroundColor Red
}

