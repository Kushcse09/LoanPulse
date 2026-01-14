/**
 * API Client for LoanPulse Backend
 */

const API_BASE_URL = 'http://localhost:8000/api/v1';

// Token management
export const getAccessToken = (): string | null => {
    return localStorage.getItem('access_token');
};

export const getRefreshToken = (): string | null => {
    return localStorage.getItem('refresh_token');
};

export const setTokens = (accessToken: string, refreshToken: string) => {
    localStorage.setItem('access_token', accessToken);
    localStorage.setItem('refresh_token', refreshToken);
};

export const clearTokens = () => {
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');
};

// Generic fetch wrapper with auth
async function apiFetch<T>(
    endpoint: string,
    options: RequestInit = {}
): Promise<T> {
    const token = getAccessToken();

    const headers: HeadersInit = {
        'Content-Type': 'application/json',
        ...options.headers,
    };

    if (token) {
        (headers as Record<string, string>)['Authorization'] = `Bearer ${token}`;
    }

    const response = await fetch(`${API_BASE_URL}${endpoint}`, {
        ...options,
        headers,
    });

    if (!response.ok) {
        const error = await response.json().catch(() => ({ detail: 'Unknown error' }));
        throw new Error(error.detail || `HTTP ${response.status}`);
    }

    return response.json();
}

// Auth API
export interface LoginCredentials {
    email: string;
    password: string;
}

export interface AuthTokens {
    access_token: string;
    refresh_token: string;
}

export interface User {
    id: string;
    email: string;
    name: string;
    role: string;
    is_active: boolean;
}

export const authApi = {
    login: async (credentials: LoginCredentials): Promise<AuthTokens> => {
        return apiFetch<AuthTokens>('/auth/login', {
            method: 'POST',
            body: JSON.stringify(credentials),
        });
    },

    getMe: async (): Promise<User> => {
        return apiFetch<User>('/auth/me');
    },
};

// Loans API
export interface Loan {
    id: string;
    borrower: string;
    lender: string;
    currency: string;
    amount: number;
    start_date: string;
    maturity_date: string;
    status: 'ACTIVE' | 'PENDING' | 'CLOSED' | 'DEFAULTED';
    created_by: string;
    created_at: string;
    updated_at: string;
}

export interface LoanListResponse {
    items: Loan[];
    total: number;
    page: number;
    page_size: number;
    pages: number;
}

export interface CreateLoanData {
    borrower: string;
    lender: string;
    currency: string;
    amount: number;
    start_date: string;
    maturity_date: string;
}

export const loansApi = {
    list: async (page = 1, pageSize = 20, search?: string): Promise<LoanListResponse> => {
        const params = new URLSearchParams({
            page: page.toString(),
            page_size: pageSize.toString(),
        });
        if (search) params.append('search', search);
        return apiFetch<LoanListResponse>(`/loans?${params}`);
    },

    get: async (id: string): Promise<Loan> => {
        return apiFetch<Loan>(`/loans/${id}`);
    },

    create: async (data: CreateLoanData): Promise<Loan> => {
        return apiFetch<Loan>('/loans', {
            method: 'POST',
            body: JSON.stringify(data),
        });
    },

    delete: async (id: string): Promise<void> => {
        await apiFetch(`/loans/${id}`, { method: 'DELETE' });
    },
};
